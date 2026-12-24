"""Plays the trader of the README again and writes its short results, table and picture. The workflow update.yml runs it after every change, and then rule_changes.py.

    python .github/update.py ftmo2step '{"daily_loss": 3, "read": "2027-01-05"}'

changes the rules of one challenge first.
"""
import datetime
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from prop_firm_simulator import NO_TIME, PASSED, Trader, ends, in_words, load, percent, simulate  # noqa: E402

CHART = ['fpflex1b', 'fpstandard3', 'ftmo1step', 'mubitepro1', '5erspro', 'e2t25k', 'ftmo2step', 'tfselect50', 'lucidflex50',
         'topstep50k', 'cti1step', 'apex50k', 'bulenox2x50']
BEFORE, AFTER = '#d4790b', '#0969da'
STOP = 0.9, 1, 1.25, 1.5  # risks in the table about stopping after two losses
DRAWDOWN = Trader(), Trader(40, 2)  # in the table about intraday and end-of-day drawdown
CONTEST = 0.75, 1, 1.5, 2, 3  # risks in the table about contests


def in_chinese(rules):
    trailing = {'day': '，每日收盘后随最高余额上移', 'trade': '，每笔交易后随最高余额上移', 'open': '，随最高净值上移（浮动盈利也算）'}.get(rules.get('trailing'), '')
    if 'stops_at' in rules:
        trailing += f"，升到初始余额 +{rules['stops_at']:g}% 为止" if rules['stops_at'] else '，升到初始余额为止'
    words = ['目标 ' + ' → '.join(f'{target:g}%' for target in rules['targets']), f"最大亏损 {rules['max_loss']:g}%{trailing}"]
    if rules.get('daily_loss'):
        words.append(f"每日亏损上限 {rules['daily_loss']:g}%" + ('（按当日开盘余额）' if rules.get('daily_from') == 'opening' else '')
                     + {True: '，触及后只暂停当天交易', 'once': '，第二次触及即失败'}.get(rules.get('daily_pause'), ''))
    whole = '全部盈利日的盈利总和' if rules.get('best_day_of') == 'winning_days' else '总盈利'
    for field, text in (('daily_profit', '单日盈利最多计入 {:g}%'), ('trade_loss', '单笔亏损达 {:g}% 即失败'), ('best_day', '最佳单日不超过' + whole + '的 {:g}%'), ('min_days', '至少 {} 个交易日'),
                        ('profitable_days', '至少 {} 个盈利日'), ('max_days', '最多 {} 个交易日')):
        if field in rules:
            words.append(text.format(rules[field]))
    return '；'.join(words)


def english_day(day):
    day = datetime.date.fromisoformat(day)
    return f'{day.day} {day:%b} {day.year}'


def number(n):
    return 'no one two three four five six seven eight nine ten eleven twelve'.split()[n] if n < 13 else str(n)


def chart(rows, title, one, half):
    """rows: name, odds at 1% and at 0.5% risk, both in percent and as text"""
    left, right, top, step = 345, 800, 92, 30
    bottom = top + step * len(rows)
    height = bottom + 34
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 {height}" font-size="14" '
           'font-family="-apple-system,\'Segoe UI\',Helvetica,Arial,\'PingFang SC\',\'Microsoft YaHei\',sans-serif" fill="#1f2328">',
           f'<rect x=".5" y=".5" width="859" height="{height - 1}" rx="10" fill="#fff" stroke="#d0d7de"/>',
           f'<text x="24" y="34" font-size="18" font-weight="600">{title}</text>',
           f'<circle cx="30" cy="58" r="6" fill="{BEFORE}"/><text x="44" y="63">{one}</text>',
           f'<circle cx="230" cy="58" r="6" fill="{AFTER}"/><text x="244" y="63">{half}</text>']
    for share in (0, 25, 50, 75, 100):
        x = left + (right - left) * share / 100
        out.append(f'<path d="M{x:.1f} {top - 8}V{bottom}" stroke="#eaeef2"/><text x="{x:.1f}" y="{bottom + 20}" text-anchor="middle" fill="#59636e" font-size="12">{share}%</text>')
    for n, (name, shares, texts) in enumerate(rows):
        y = top + step * n + 10
        xs = [left + (right - left) * share / 100 for share in shares]
        out.append(f'<text x="24" y="{y + 5}">{name}</text><path d="M{xs[0]:.1f} {y}H{xs[1]:.1f}" stroke="#afb8c1" stroke-width="3"/>')
        for x, text, color, other in ((xs[0], texts[0], BEFORE, xs[1]), (xs[1], texts[1], AFTER, xs[0])):
            anchor, shift = ('end', -11) if x <= other else ('start', 11)
            out.append(f'<circle cx="{x:.1f}" cy="{y}" r="6" fill="{color}"/><text x="{x + shift:.1f}" y="{y + 5}" text-anchor="{anchor}" font-weight="600" fill="{color}">{text}</text>')
    return '\n'.join([*out, '</svg>', ''])


def put(text, name, block):
    start, end = f'<!-- {name}:start -->', f'<!-- {name}:end -->'
    head, rest = text.split(start)
    return f'{head}{start}\n{block}\n{end}{rest.split(end)[1]}'


def change_rules(name, change):
    """change: JSON with the new fields of the challenge, null removes a field"""
    path = ROOT / 'rules.json'
    challenges = json.loads(path.read_text(encoding='utf-8'))
    if name not in [c['id'] for c in challenges]:
        sys.exit(f'rules.json has no {name}')
    challenges = [{**c, **json.loads(change)} if c['id'] == name else c for c in challenges]
    lines = ['  ' + json.dumps({k: v for k, v in c.items() if v is not None}, ensure_ascii=False) for c in challenges]
    path.write_text('[\n' + ',\n'.join(lines) + '\n]\n', encoding='utf-8')


def main():
    if sys.argv[1:]:
        change_rules(*sys.argv[1:])
    rules = load(ROOT / 'rules.json')
    counts = {c['id']: result for c, result in zip(rules, simulate(rules))}
    odds = {name: [percent(ends(count)[PASSED], count) for count in result] for name, result in counts.items()}
    shares = {name: [ends(count)[PASSED] / sum(count.values()) * 100 for count in result] for name, result in counts.items()}
    by_odds = sorted(rules, key=lambda c: -shares[c['id']][0])
    names = {c['id']: c['name'] for c in rules}
    drawn = sorted(CHART, key=lambda name: shares[name][0] - shares[name][1])
    drawn = [(names[name], shares[name], odds[name]) for name in drawn]
    (flex, flex_half), (option, option_half) = odds['fpflex1b'], odds['bulenox2x50']

    ftmo = [c for c in rules if c['id'] == 'ftmo2step']
    coin, free = (round(10_000 / ends(simulate(ftmo, Trader(50, 1, costs=costs), [1])[0][0])[PASSED]) for costs in (5, 0))
    changes = load(ROOT / 'rule_changes.json')
    one_step = [c for c in rules if c['id'] == 'ftmo1step']
    now, stops = ([percent(ends(count)[PASSED], count) for count in simulate(one_step, Trader(stop=stop), STOP)[0]] for stop in (0, 2))
    if now[0] != stops[0] or now[3] != stops[3]:
        sys.exit('On FTMO 1-Step, the stop now changes the odds at 0.9% or 1.5% risk too. Write the sentences about it again')

    options = [{**c, 'open_losses': True} for c in rules if c['id'] in ('bulenox1x50', 'bulenox2x50')]
    kinds = [[[percent(ends(count)[PASSED], count) for count in counts] for counts in simulate(options, trader)] for trader in DRAWDOWN]
    (intraday, _), (end_of_day, _) = kinds[0]

    contests = load(ROOT / 'contest.json')
    played = simulate(contests, risks=CONTEST)
    two_weeks, month, no_daily, challenge = ([percent(ends(count)[PASSED], count) for count in counts] for counts in played)
    contest = [f'| {risk:g}% | ' + ' | '.join(row) + ' |' for risk, *row in zip(CONTEST, two_weeks, month, challenge)]
    no_time = percent(ends(played[1][1])[NO_TIME], played[1][1])
    two_trades = [percent(ends(count)[PASSED], count) for count in simulate(contests[1:2], Trader(trades=2), (2.3, 2.5))[0]]

    # The first result compares pass rates that the firms published with a coin. It belongs to pass_rates.json, and test_pass_rates checks it.
    languages = {
        'README.md': dict(
            picture='odds.svg', texts=('Odds of passing: 45% wins, each win 1.5 times a loss, 3 trades a day', '1% risk per trade', '0.5% risk per trade'),
            alt=f'The same trader at 1% and at 0.5% risk per trade in {len(drawn)} prop firm challenges',
            short='- **At the six prop firms we could check, 9% to 36% of challenges are passed, depending on the firm. A simulated coin flip under the same rules passes 7% to 29%.** '
                  "The first range comes from the firms' own pages. The overlap doesn't mean that traders are guessing. [Firm by firm](#traders-and-a-coin-flip) · [What if a whole contest flipped a coin?](#what-if-everyone-flipped-a-coin)\n"
                  f"- **A trader who makes money on average (45% wins, each win 1.5 times a loss, 3 trades a day) passes FundingPips' 1 Step Flex {flex} of the time at 1% risk per trade, and {flex_half} at 0.5%.** "
                  'At 1% risk, two losses at the start of a day, with costs, already break its 2% daily limit. At 0.5%, even three losses in a day stay within it. [Contest or challenge? The best risk is not the same](#contest-or-challenge)\n'
                  '- **Bulenox sells the same &#36;50K challenge with two kinds of drawdown: same list price, same target, same &#36;2,500 limit. '
                  f'At 1% risk per trade, that trader passes {intraday} of the time if open profit moves the limit, and {end_of_day} if it only moves at the end of the day.** '
                  'Open losses count in both. [Intraday or end-of-day?](#intraday-or-end-of-day-drawdown)\n'
                  f"- **On FTMO's 1-Step, a stop for the day after two losses takes that trader's odds of passing from {now[1]} to {stops[1]} at 1% risk per trade.** "
                  'With costs, three losses in one day take 3.15% and break the 3% daily limit. At 0.9% risk, they fit under it, and the stop makes no difference. '
                  f'[When the stop helps, and when it does not](#stop-after-two-losses) · [All {len(changes) // 2} rule changes](rule-changes.md)\n\n'
                  "Apart from the firms' own pass rates, all odds here are simulated: 10,000 attempts each, 3 trades a day, costs of 5% of the risk. Only closed trades count, except where it says that open losses do. "
                  'The trader is made up. The coin wins half of its trades, a win is as large as a loss, and it risks 1% (0.5% at Earn2Trade).',
            coin=f"The same coin passes both steps of today's FTMO 2-Step about once in {number(coin)} tries. Without trading costs, it would be once in {number(free)}: "
                 'step 1 needs a 10% profit and lasts about 100 trades on average, so costs alone take 5% of the account.',
            finding='**Smaller is not always better.** Bulenox’s Option 2 ($50K) ends after 30 days. '
                    f'At 0.5% risk, this trader often runs out of time and passes in {option_half} of the attempts. At 1% risk, it is {option}.\n\n'
                    'For Apex, the picture counts open profit and open losses, because open profit raises its limit.',
            head='| Challenge | 1% risk | 0.5% risk | Rules | Firm’s page, read on |', words=in_words, day=english_day,
            stop='| Risk per trade | All three trades | Stop after two losses |',
            drawdown='| Trader | Risk per trade | Option 1: open profit moves the limit | Option 2: it moves at the end of the day |',
            traders=('45% wins, each win 1.5 times a loss', '40% wins, each win 2 times a loss'),
            basis=f'Open losses count in both columns. The table of all challenges shows {option} for Option 2, because it leaves them out there.',
            contest=['| Risk per trade | Two-week contest: +20% | One-month contest: +20% | 2-Step challenge: +8%, then +5% |', '|---:|---:|---:|---:|', *contest, '',
                     'Open losses count in all three columns. A month is 22 trading days here, two weeks are 10.', '',
                     f'- **In the one-month contest, {month[2]} of the attempts reach +20% at 1.5% risk, but only {month[3]} at 2%.** With costs, three losses in one day take 4.7% at 1.5% risk and fit under the 5% daily limit. At 2%, they take 6.3% and end the contest. The drop comes at about 1.6% risk. In the two-week contest, there is none: {two_weeks[2]} and {two_weeks[3]}.',
                     f'- **In this challenge, less risk is better.** It has no deadline, so the less this trader risks, the more often they pass. In the one-month contest, {no_time} of the attempts at 1% risk run out of time.',
                     f'- **With two trades a day, the drop comes at about 2.4%.** At 2.3% risk, {two_trades[0]} of the attempts then reach +20% within a month, at 2.5% only {two_trades[1]}.',
                     f'- **Without a daily limit, there is no such drop.** Within a month, {no_daily[3]} of the attempts reach +20% at 2% risk, and {no_daily[4]} at 3%.',
                     '- **20% is only an example.** Nobody knows before the end what it takes to win. For another target, other limits or another length, change [`contest.json`](contest.json).']),
        'README.zh-CN.md': dict(
            picture='odds-zh.svg', texts=('胜率 45%、盈亏比 1.5、每天 3 笔的交易者：考核通过率', '单笔风险 1%', '单笔风险 0.5%'),
            alt=f'同一个交易者在 {len(drawn)} 个 Prop Firm 考核中的通过率：单笔风险 1% 与 0.5%',
            short='- **我们找到六家公布了考核通过率、当时规则也查得到的 Prop Firm，通过率从 9% 到 36% 不等。规则相同，但每笔输赢都靠抛硬币决定，模拟通过率是 7% 到 29%。** '
                  '前一组数字来自各公司自己的页面。两组数字的范围有重叠，但这不代表交易者在瞎猜。[逐家对比](#真实通过率与抛硬币) · [如果整场比赛的人都抛硬币呢？](#如果所有人都抛硬币)\n'
                  f'- **一个平均下来能赚钱的交易者（胜率 45%，盈亏比 1.5，每天 3 笔）参加 FundingPips 1 Step Flex：单笔风险 1% 时，模拟通过率为 {flex}；0.5% 时为 {flex_half}。** '
                  '风险 1% 时，只要有一天头两笔都亏，加上成本就是 2.1%，超过 2% 的每日亏损上限；风险 0.5% 时，一天三笔全亏也碰不到。[换成交易比赛，结果就不一样了](#比赛还是考核)\n'
                  '- **Bulenox 的同一个 &#36;50K 考核有两种移动回撤可选，原价、目标和 &#36;2,500 的回撤额度都一样。'
                  f'单笔风险 1% 时，如果浮动盈利也会抬高回撤线，这个交易者的通过率是 {intraday}；如果回撤线只在每日收盘后上移，是 {end_of_day}。** '
                  '两个数字都计入了浮动亏损。[实时移动回撤还是日终移动回撤？](#实时移动回撤还是日终移动回撤)\n'
                  f'- **考 FTMO 1-Step，单笔风险 1% 时，这个交易者只要连亏两笔当天就停手，通过率就从 {now[1]} 升到 {stops[1]}。** '
                  '一天三笔全亏，加上成本是 3.15%，超过 3% 的每日亏损上限，会直接出局。风险 0.9% 时还在上限之内，停不停手没有差别。'
                  f'[什么时候停手有用，什么时候没用](#连亏两笔就停手) · [全部 {len(changes) // 2} 项规则变化](rule-changes.zh-CN.md)\n\n'
                  '除各公司自己公布的通过率外，这里都是模拟结果：各模拟 10,000 次，每天 3 笔，成本为单笔风险的 5%。除注明计入浮动亏损的地方外，只按已平仓的盈亏计算。交易者是虚构的；抛硬币为胜率 50%，盈亏比 1，单笔风险 1%（Earn2Trade 为 0.5%）。',
            coin=f'同样靠抛硬币，考 {coin} 次现在的 FTMO 2-Step，大约能过 1 次（两个阶段都过）。如果没有交易成本，大约 {free} 次能过 1 次：第一阶段要赚 10%，平均要做约 100 笔，光是成本就占账户的 5%。',
            finding='**风险不是越低越好。** Bulenox 的 Option 2（$50K）限时 30 天。'
                    f'单笔风险 0.5% 时，这个交易者常常来不及达标，通过率是 {option_half}；单笔风险 1% 时是 {option}。\n\n'
                    '图中的 Apex 计入了浮动盈利和浮动亏损，因为浮动盈利也会抬高它的回撤线。',
            head='| 考核 | 风险 1% | 风险 0.5% | 规则 | 官方页面（查阅日期） |', words=in_chinese, day=str,
            stop='| 单笔风险 | 三笔都做 | 连亏两笔就停手 |',
            drawdown='| 交易者 | 单笔风险 | Option 1：浮动盈利也抬高回撤线 | Option 2：回撤线只在每日收盘后上移 |',
            traders=('胜率 45%，盈亏比 1.5', '胜率 40%，盈亏比 2'),
            basis=f'两列都计入了浮动亏损。在全部考核的表格里，Option 2 是 {option}，因为那里没有计入浮动亏损。',
            contest=['| 单笔风险 | 两周比赛：赚到 20% | 一个月比赛：赚到 20% | 两阶段考核：目标 8% → 5% |', '|---:|---:|---:|---:|', *contest, '',
                     '三列都计入了浮动亏损。一个月按 22 个交易日计算，两周按 10 个。', '',
                     f'- **在一个月的比赛里，单笔风险 1.5% 时，这个交易者有 {month[2]} 的概率赚到 20%；风险 2% 时只有 {month[3]}。** 一天三笔全亏，加上成本，风险 1.5% 时是 4.7%，还在 5% 的每日亏损上限之内；风险 2% 时是 6.3%，直接出局。分界点在 1.6% 左右。两周的比赛里几乎没有差别：{two_weeks[2]} 和 {two_weeks[3]}。',
                     f'- **在这个考核里，风险越低越好。** 它没有期限，所以单笔风险越低，这个交易者的通过率越高。而在一个月的比赛里，风险 1% 时有 {no_time} 的模拟还没分出结果，时间就到了。',
                     f'- **每天只做两笔时，分界点在 2.4% 左右。** 风险 2.3% 时，一个月内赚到 20% 的概率是 {two_trades[0]}；风险 2.5% 时是 {two_trades[1]}。',
                     f'- **没有每日亏损上限，就没有这个分界点。** 一个月内赚到 20% 的概率，风险 2% 时是 {no_daily[3]}，3% 时是 {no_daily[4]}。',
                     '- **20% 只是举例。** 要赚多少才能获奖，比赛结束前谁也不知道。想换目标、亏损上限或天数，可以改 [`contest.json`](contest.json)。']),
    }
    for name, words in languages.items():
        text = (ROOT / name).read_text(encoding='utf-8')
        if f' {len(rules)} ' not in text.split('<!--')[0]:
            sys.exit(f'{name} does not say that there are {len(rules)} challenges')
        (ROOT / words['picture']).write_text(chart(drawn, *words['texts']), encoding='utf-8')
        table = [words['head'], '|---|---:|---:|---|---|'] + [
            f"| {c['name'].replace('$', '&#36;')}{' \\*' if c.get('trailing') == 'open' else ''}{' †' if c.get('daily_pause') and not c.get('daily_loss') else ''} | {odds[c['id']][0]} | {odds[c['id']][1]} | {words['words'](c)} | [{words['day'](c['read'])}]({c['source']}) |" for c in by_odds]
        text = put(text, 'short', words['short'])
        text = put(text, 'picture', f"<img src='{words['picture']}' width='860' alt='{words['alt']}'>\n\n{words['finding'].replace('$', '&#36;')}")
        text = put(text, 'table', '\n'.join(table))
        text = put(text, 'stop', '\n'.join([words['stop'], '|---:|---:|---:|'] + [f'| {risk:g}% | {all_three} | {two} |' for risk, all_three, two in zip(STOP, now, stops)]))
        lines = [f'| {who} | {risk:g}% | {one} | {two} |' for who, pair in zip(words['traders'], kinds) for risk, one, two in zip((1, 0.5), *pair)]
        text = put(text, 'drawdown', '\n'.join([words['drawdown'], '|---|---:|---:|---:|', *lines, '', words['basis']]))
        text = put(text, 'coin', words['coin'])
        text = put(text, 'contest', '\n'.join(words['contest']))
        (ROOT / name).write_text(text, encoding='utf-8')


if __name__ == '__main__':
    main()
