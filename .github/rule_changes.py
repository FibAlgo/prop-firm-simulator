"""Plays every pair in rule_changes.json and writes the odds into rule-changes.md, rule-changes.zh-CN.md, their pictures and the READMEs.

    python .github/rule_changes.py

The workflow update.yml runs it after every change. All numbers in the texts below are counted again. The words around them are not: read the
sentences about FTMO, Take Profit Trader, HyroTrader and Earn2Trade again when one of their pairs changes.
"""
import datetime
import re

from update import ROOT, english_day, number, put  # first, because it tells Python where the simulator is
from prop_firm_simulator import PASSED, Trader, ends, load, simulate

RISKS = 1, 0.5
OTHERS = Trader(40, 2), Trader(55, 1), Trader(50, 1), Trader(trades=1), Trader(trades=5)
KINDS = 'stricter', 'looser'
DOWN, UP, SAME, GREY = '#d4790b', '#0969da', '#8c959f', '#59636e'


def play(changes, trader, risks):
    """For each pair {risk: (passes before, passes now)}, out of 10,000 attempts"""
    passes = [[ends(count)[PASSED] for count in counts] for counts in simulate(changes, trader, risks)]
    return [dict(zip(risks, zip(before, now))) for before, now in zip(passes[::2], passes[1::2])]


def moved(odds, risk):
    before, now = odds[risk]
    return abs(now - before) >= 100  # one percentage point


def points(passes):
    return (passes + 50) // 100


def share(passes):
    return '<1%' if passes < 100 else '>99%' if passes > 9900 else f'{points(passes)}%'


def go(odds, risk, change, same):
    before, now = map(share, odds[risk])
    return same.format(now) if before == now else change.format(before, now)


def chart(rows, words):
    out, y = [], 112
    for kind in KINDS:
        group = [row for row in rows if row[0]['change'] == kind]
        out.append(f'<text x="24" y="{y + 4}" font-size="13" font-weight="600" fill="{GREY}">{words[kind]} ({len(group)})</text>')
        y += 18
        for change, odds in group:
            line, name, what = y + 18, change['name'][:-5], words['short'](change)
            out.append(f'<text x="24" y="{y + 14}" font-weight="600">{name}</text><text x="24" y="{y + 30}" font-size="12" fill="{GREY}">{what}</text>')
            for risk, left in zip(RISKS, (350, 635)):
                before, now = odds[risk]
                a, b = left + before * 0.024, left + now * 0.024
                old, new = (share(passes).replace('<', '&lt;') for passes in (before, now))
                if not moved(odds, risk):
                    out.append(f'<circle cx="{b:.1f}" cy="{line}" r="6" fill="{SAME}"/><text x="{b + 11:.1f}" y="{line + 5}" fill="{GREY}">{new}</text>')
                    continue
                color, side, from_, to = (UP, 11, 'end', 'start') if now > before else (DOWN, -11, 'start', 'end')
                out.append(f'<path d="M{a:.1f} {line}H{b:.1f}" stroke="{color}" stroke-width="3" opacity=".45"/>')
                out.append(f'<circle cx="{a:.1f}" cy="{line}" r="5" fill="#fff" stroke="{GREY}" stroke-width="2"/>'
                           f'<text x="{a - side:.1f}" y="{line + 5}" text-anchor="{from_}" fill="{GREY}">{old}</text>')
                out.append(f'<circle cx="{b:.1f}" cy="{line}" r="6" fill="{color}"/>'
                           f'<text x="{b + side:.1f}" y="{line + 5}" text-anchor="{to}" font-weight="600" fill="{color}">{new}</text>')
            y += 40
        y += 16
    bottom, height = y - 10, y + 52
    before, lower, higher, same = words['legend']
    head = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 %d" font-size="14" ' % height
            + 'font-family="-apple-system,\'Segoe UI\',Helvetica,Arial,\'PingFang SC\',\'Microsoft YaHei\',sans-serif" fill="#1f2328">',
            f'<rect x=".5" y=".5" width="899" height="{height - 1}" rx="10" fill="#fff" stroke="#d0d7de"/>',
            f'<text x="24" y="34" font-size="19" font-weight="600">{words["title"]}</text>',
            f'<circle cx="30" cy="57" r="5" fill="#fff" stroke="{GREY}" stroke-width="2"/><text x="42" y="62">{before}</text>'
            f'<circle cx="106" cy="57" r="6" fill="{DOWN}"/><text x="118" y="62">{lower}</text><circle cx="210" cy="57" r="6" fill="{UP}"/><text x="222" y="62">{higher}</text>'
            f'<circle cx="318" cy="57" r="6" fill="{SAME}"/><text x="330" y="62">{same}</text>']
    for risk, left in zip(RISKS, (350, 635)):
        head.append(f'<text x="{left}" y="92" font-weight="600">{words["risk"].format(risk)}</text>')
        for percent in (0, 25, 50, 75, 100):
            x = left + percent * 2.4
            head.append(f'<path d="M{x:.0f} 104V{bottom}" stroke="#eaeef2"/><text x="{x:.0f}" y="{bottom + 16}" text-anchor="middle" fill="{GREY}" font-size="11">{percent}%</text>')
    foot = f'<text x="24" y="{bottom + 44}" font-size="12" fill="{GREY}">{words["foot"]}</text>'
    return '\n'.join([*head, *out, foot, '</svg>', ''])


def table(rows, words):
    out = [words['head'], '|---|---|---:|---:|']
    for kind in KINDS:
        out.append(f'| | **{words[kind]}** | | |')
        for change, odds in rows:
            if change['change'] == kind:
                old, new, only = words['links']
                links = f'[{old}]({change["source_before"]}), [{new}]({change["source"]})' if 'source_before' in change else f'[{only}]({change["source"]})'
                cells = ' | '.join('&nbsp;→&nbsp;'.join(map(share, odds[risk])) for risk in RISKS)
                out.append(f'| {words["day"](change["since"])} | **{change["name"][:-5]}**{words["colon"]}{change[words["what"]]} ({links}) | {cells} |')
    return '\n'.join([*out, '', words['read']])


def long_day(day):
    day = datetime.date.fromisoformat(day)
    return f'{day.day} {day:%B} {day.year}'


def main():
    changes = load(ROOT / 'rule_changes.json')
    rows = sorted(zip(changes[1::2], play(changes, Trader(), (1, 0.9, 0.5, 0.3))),
                  key=lambda row: [-abs(now - before) for before, now in (row[1][risk] for risk in RISKS)])
    others = [play(changes, trader, RISKS) for trader in OTHERS]
    large, small = (sorted(sum(moved(odds, risk) for odds in played) for played in others) for risk in RISKS)
    still, still_small = (sum(not moved(odds, risk) for _, odds in rows) for risk in RISKS)
    stricter, looser = (sum(change['change'] == kind for change, _ in rows) for kind in KINDS)
    n, firms = len(rows), len({change['firm'] for change, _ in rows})
    read = sorted({change['read'] for change, _ in rows})
    named = {change['name'][:-5]: odds for change, odds in rows}
    swing, classic, hyro, deadline = (named[name] for name in ('FTMO 2-Step Swing', 'Take Profit Trader $25K Classic', 'HyroTrader One-Step', 'Earn2Trade $50K'))
    late, late_small, late_tiny = (points(before) - points(now) for before, now in (deadline[risk] for risk in (1, 0.5, 0.3)))
    en, to, both = ('go from {} to {}', 'stay at {}'), ('{} to {}', 'still {}'), ('{} to {}', '{0} to {0}')
    zh = '从 {} 变为 {}', '仍是 {}'

    english = dict(
        page='rule-changes.md', readme='README.md', picture='rule-changes.svg',
        title=f'{n} prop firm rule changes, one trader: how often it passes before and after',
        legend=('before', 'now, lower', 'now, higher', 'less than one point apart'), stricter='Stricter rules', looser='Looser rules', risk='{:g}% risk per trade',
        foot='Simulation, not real pass rates: a made-up trader, 45% wins, 1.5:1, 3 trades a day, costs 5% of the risk, 10,000 attempts each, closed trades only.',
        short=lambda change: re.sub(r'(\d%?) to (\$?\d)', r'\1 → \2', change.get('short', change['what'])),
        head='| Since | What changed | 1% risk | 0.5% risk |', links=('before', 'now', 'source'), colon=': ', what='what',
        day=lambda day: (english_day(day) if len(day) == 10 else english_day(day + '-01')[2:]).replace(' ', '&nbsp;'),
        read="Firms' pages read " + (f'on {long_day(read[0])}.' if len(read) == 1 else f'between {long_day(read[0])} and {long_day(read[-1])}.'),
        lead=f'**Not across the board. Since November 2026, {number(firms)} prop firms have changed the rules of {n} challenges: {number(stricter)} got stricter, '
             f'{number(looser)} got looser. For a trader who risks 0.5% per trade, {number(still_small)} of the {n} changes move the odds of passing by less than one point.** '
             f'At 1% risk, only {number(still)} do.\n\n'
             f'<img src="rule-changes.svg" width="900" alt="{n} rule changes: how often the same trader passes before and after, at 1% and at 0.5% risk per trade">',
        reasons='- **A daily limit matters at 1% risk and hardly at 0.5%.** With costs, three losses in one day take 3.15% at 1% risk, 2.84% at 0.9% and 1.58% at 0.5%. '
                'For Swing accounts of clients in [Thailand and the Philippines](#which-countries-have-ftmos-new-swing-rules), FTMO cut the daily limit from 5% to 3% and raised the second target: '
                f'the odds {go(swing, 1, *en)} at 1% risk, {go(swing, 0.9, *en)} at 0.9% and {go(swing, 0.5, *en)} at 0.5%. Its standard 2-Step keeps the old rules.\n'
                f'- **The maximum loss matters at 0.5% too.** Take Profit Trader took $500 off its $25K Classic plan: {go(classic, 1, *to)} at 1% risk, {go(classic, 0.5, *to)} at 0.5%. '
                f'HyroTrader went the other way with its One-Step, from 6% to 8%: {go(hyro, 1, *to)}, and {go(hyro, 0.5, *to)}.\n'
                f"- **A deadline costs small risks more.** Earn2Trade's 60 days take {late} points at 1% risk, {late_small} points at 0.5% and {late_tiny} points at 0.3%.",
        swing='**Thailand and the Philippines, FTMO told us on 24 December 2026.** [Its own page](https://ftmo.com/en/trading-objectives/#2-step-max-daily-loss) only says “selected countries”.\n\n'
              '- **What is different there?** A 2-Step Swing account bought since 17 December 2026 has a 3% daily limit instead of 5%, and so has the FTMO account that follows. '
              'The target of the second step, Verification, is 6% instead of 5%.\n'
              '- **What does it do to the odds?** For a trader who wins 45% of the trades, makes 1.5 times the risk with each win, trades 3 times a day and pays 5% of the risk in costs, the odds of passing go '
              f'from {go(swing, 1, *both)} at 1% risk per trade and from {go(swing, 0.9, *both)} at 0.9%. At 0.5%, they {go(swing, 0.5, *en)}. '
              'With costs, three losses in one day take 3.15% at 1% risk and break the new limit. At 0.9% they take 2.84% and fit.\n'
              '- **In other countries, Swing accounts keep the old rules.** The standard 2-Step has not changed anywhere. The list can change, so look at the order form before you pay: it shows the rules you get.',
        others=f'At 0.5% risk, {small[0]} to {small[-1]} of the {n} changes moved their odds by at least one point. At 1% risk, {large[0]} to {large[-1]} did.',
        summary=f'Since November 2026, {number(firms)} firms have changed the rules of {n} challenges: {number(stricter)} got stricter, {number(looser)} got looser.\n\n'
                "**FTMO's new 2-Step Swing rules are only for clients in Thailand and the Philippines, FTMO told us on 24 December 2026.** Its own page says “selected countries”. "
                'The daily limit there is 3% instead of 5%. For a trader who wins 45% of the trades and makes 1.5 times the risk with each win, the odds of passing go '
                f'from {go(swing, 1, *both)} at 1% risk per trade and from {go(swing, 0.9, *both)} at 0.9%. At 0.5%, they {go(swing, 0.5, *en)}. '
                "[More about FTMO's Swing rules](rule-changes.md#which-countries-have-ftmos-new-swing-rules)")

    chinese = dict(
        page='rule-changes.zh-CN.md', readme='README.zh-CN.md', picture='rule-changes-zh.svg',
        title=f'{n} 项 Prop Firm 规则变化：同一个交易者，变化前后的通过率',
        legend=('之前', '现在，更低', '现在，更高', '相差不到 1 个百分点'), stricter='规则变严', looser='规则放宽', risk='单笔风险 {:g}%',
        foot='模拟结果，不是真实通过率：虚构的交易者，胜率 45%，盈亏比 1.5，每天 3 笔，成本为单笔风险的 5%，各模拟 10,000 次，只计算已平仓的交易。',
        short=lambda change: change.get('short_zh', change['what_zh']),
        head='| 生效日期 | 变化 | 风险&nbsp;1% | 风险&nbsp;0.5% |', links=('之前', '现在', '来源'), colon='：', what='what_zh', day=lambda day: day.replace('-', '\u2011'),  # hyphens at which the line does not break
        read=f'官方页面查阅日期：{" 至 ".join(sorted({read[0], read[-1]}))}。',
        lead=f'**没有全面变难。2026 年 11 月以来，{firms} 家公司修改了 {n} 个考核的规则：{stricter} 个变严，{looser} 个放宽。'
             f'单笔风险 0.5% 的交易者，{n} 项变化里有 {still_small} 项对通过率的影响不到 1 个百分点。** 风险 1% 时，只有 {still} 项是这样。\n\n'
             f'<img src="rule-changes-zh.svg" width="900" alt="{n} 项规则变化：同一个交易者在单笔风险 1% 和 0.5% 时，变化前后的通过率">',
        reasons='- **每日亏损上限：风险 1% 时影响很大，0.5% 时几乎没有影响。** 加上成本，一天三笔全亏，风险 1% 时亏 3.15%，0.9% 时亏 2.84%，0.5% 时亏 1.58%。'
                'FTMO 把[泰国和菲律宾](#ftmo-的-swing-新规适用于哪些国家)客户 Swing 账户的每日亏损上限从 5% 降到 3%，同时提高了第二阶段目标：'
                f'通过率在风险 1% 时{go(swing, 1, *zh)}，0.9% 时{go(swing, 0.9, *zh)}，0.5% 时{go(swing, 0.5, *zh)}。标准版 2-Step 的规则没有变。\n'
                f'- **最大亏损：风险 0.5% 时同样有影响。** Take Profit Trader 把 $25K Classic 的最大亏损减少了 $500：风险 1% 时{go(classic, 1, *zh)}，0.5% 时{go(classic, 0.5, *zh)}。'
                f'HyroTrader One-Step 则从 6% 放宽到 8%：风险 1% 时{go(hyro, 1, *zh)}，0.5% 时{go(hyro, 0.5, *zh)}。\n'
                f'- **期限：风险越小，影响越大。** Earn2Trade 的 60 天期限让通过率在风险 1% 时下降 {late} 个百分点，0.5% 时下降 {late_small} 个，0.3% 时下降 {late_tiny} 个。',
        swing='**泰国和菲律宾。这是 FTMO 在 2026 年 12 月 24 日告诉我们的。** [它的官方页面](https://ftmo.com/en/trading-objectives/#2-step-max-daily-loss)只写了 “selected countries”（部分国家）。\n\n'
              '- **那里的规则有什么不同？** 2026 年 12 月 17 日起购买的 2-Step Swing 账户，每日亏损上限是 3%，不再是 5%，通过考核后拿到的 FTMO 账户也一样。第二阶段（Verification）的目标从 5% 升到 6%。\n'
              '- **通过率变了多少？** 以胜率 45%、盈亏比 1.5、每天 3 笔、成本为单笔风险 5% 的交易者为例：'
              f'单笔风险 1% 时，通过率{go(swing, 1, *zh)}；0.9% 时{go(swing, 0.9, *zh)}；0.5% 时{go(swing, 0.5, *zh)}。'
              '加上成本，一天三笔全亏，风险 1% 时亏 3.15%，超过新上限；0.9% 时亏 2.84%，还在上限之内。\n'
              '- **其他国家的 Swing 账户仍是旧规则。** 标准版 2-Step 在所有国家都没有变。名单以后可能会变，付款前请看订单页面，上面会显示你适用的规则。',
        others=f'风险 0.5% 时，{n} 项变化里有 {small[0]} 到 {small[-1]} 项让他们的通过率变动了至少 1 个百分点；风险 1% 时有 {large[0]} 到 {large[-1]} 项。',
        summary=f'2026 年 11 月以来，{firms} 家公司修改了 {n} 个考核的规则：{stricter} 个变严，{looser} 个放宽。'
                '\n\n'
                '**FTMO 2-Step Swing 的新规只适用于泰国和菲律宾的客户，这是 FTMO 在 2026 年 12 月 24 日告诉我们的。** 它的官方页面只写了 “selected countries”（部分国家）。'
                '在这两个国家，每日亏损上限是 3%，不再是 5%。以胜率 45%、盈亏比 1.5 的交易者为例，'
                f'单笔风险 1% 时，通过率{go(swing, 1, *zh)}；0.9% 时{go(swing, 0.9, *zh)}；0.5% 时{go(swing, 0.5, *zh)}。'
                '[FTMO Swing 新规详细说明](rule-changes.zh-CN.md#ftmo-的-swing-新规适用于哪些国家)')

    for words in (english, chinese):
        (ROOT / words['picture']).write_text(chart(rows, words), encoding='utf-8')
        page, readme = ROOT / words['page'], ROOT / words['readme']
        text = page.read_text(encoding='utf-8')
        for name, block in (('lead', words['lead']), ('reasons', words['reasons']), ('swing', words['swing']), ('table', table(rows, words))):
            text = put(text, name, block.replace('$', '&#36;'))
        text = re.sub('(?<=<!-- others:start -->).*?(?=<!-- others:end -->)', words['others'], text)
        page.write_text(text, encoding='utf-8')
        readme.write_text(put(readme.read_text(encoding='utf-8'), 'change', words['summary'].replace('$', '&#36;')), encoding='utf-8')


if __name__ == '__main__':
    main()
