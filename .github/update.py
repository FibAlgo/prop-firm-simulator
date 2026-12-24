"""Plays the trader of the README again and writes its tables and pictures. The workflow update.yml runs it after every change.

    python .github/update.py ftmo2step '{"daily_loss": 3, "read": "2027-01-05"}'

changes the rules of one challenge first.
"""
import datetime
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from prop_firm_simulator import PASSED, ends, in_words, load, percent, simulate  # noqa: E402

CHART = ['fpflex1b', 'fpstandard3', 'ftmo1step', 'mubitepro1', '5erspro', 'e2t25k', 'ftmo2step', 'tfselect50', 'lucidflex50',
         'topstep50k', 'cti1step', 'apex50k', 'bulenox2x50']
BEFORE, AFTER = '#d4790b', '#0969da'


def in_chinese(rules):
    trailing = {'day': '，每日收盘后随最高余额上移', 'trade': '，每笔交易后随最高余额上移'}.get(rules.get('trailing'), '')
    if 'stops_at' in rules:
        trailing += f"，升到初始余额 +{rules['stops_at']:g}% 为止" if rules['stops_at'] else '，升到初始余额为止'
    words = ['目标 ' + ' → '.join(f'{target:g}%' for target in rules['targets']), f"最大亏损 {rules['max_loss']:g}%{trailing}"]
    if rules.get('daily_loss'):
        words.append(f"每日亏损上限 {rules['daily_loss']:g}%" + ('（按当日开盘余额）' if rules.get('daily_from') == 'opening' else ''))
    for field, text in (('trade_loss', '单笔亏损达 {:g}% 即失败'), ('best_day', '最佳单日不超过总盈利的 {:g}%'), ('min_days', '至少 {} 个交易日'),
                        ('profitable_days', '至少 {} 个盈利日'), ('max_days', '最多 {} 个交易日')):
        if field in rules:
            words.append(text.format(rules[field]))
    return '；'.join(words)


def english_day(day):
    day = datetime.date.fromisoformat(day)
    return f'{day.day} {day:%b} {day.year}'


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
    changes = load(ROOT / 'rule_changes.json')
    counts = {c['id']: result for c, result in zip(rules, simulate(rules))}
    odds = {name: [percent(ends(count)[PASSED], count) for count in result] for name, result in counts.items()}
    shares = {name: [ends(count)[PASSED] / sum(count.values()) * 100 for count in result] for name, result in counts.items()}
    risks = sorted({risk for now in changes[1::2] for risk in now['risks']})
    results = [dict(zip(risks, result)) for result in simulate(changes, risks=risks)]
    pairs = sorted(zip(changes[1::2], results[::2], results[1::2]), key=lambda pair: -abs(
        ends(pair[1][pair[0]['risks'][0]])[PASSED] - ends(pair[2][pair[0]['risks'][0]])[PASSED]))
    by_odds = sorted(rules, key=lambda c: -shares[c['id']][0])
    names = {c['id']: c['name'] for c in rules}
    drawn = sorted(CHART, key=lambda name: shares[name][0] - shares[name][1])
    drawn = [(names[name], shares[name], odds[name]) for name in drawn]
    (flex, flex_half), (option, option_half) = odds['fpflex1b'], odds['bulenox2x50']

    languages = {
        'README.md': dict(
            picture='odds.svg', texts=('How often the same trader passes', '1% risk per trade', '0.5% risk per trade'),
            alt=f'The same trader at 1% and at 0.5% risk per trade in {len(drawn)} prop firm challenges',
            finding=f'**The same trader passes FundingPips’ 1 Step Flex with the 2% daily limit in {flex} of the attempts at 1% risk per trade, and in {flex_half} at 0.5%.** '
                    'At 1%, a day that starts with two losses costs 2.1% with fees, and the challenge is over. At 0.5%, not even three losses reach the limit. '
                    f'Less risk is not always better: with a 30-day deadline it can take too long. At Bulenox’s Option 2 ($50K) the odds go from {option} to {option_half}.',
            head='| Challenge | 1% risk | 0.5% risk | Rules | Firm’s page, read on |', words=in_words, day=english_day,
            changes='| Since | What changed | Risk | Before | Now |', what='what', colon=': ', source='source'),
        'README.zh-CN.md': dict(
            picture='odds-zh.svg', texts=('同一个交易者的通过率', '单笔风险 1%', '单笔风险 0.5%'),
            alt=f'同一个交易者在 {len(drawn)} 个 Prop Firm 考核中的通过率：单笔风险 1% 与 0.5%',
            finding=f'**同一个交易者参加 FundingPips 1 Step Flex（每日亏损上限 2%）：单笔风险 1% 时通过率为 {flex}，降到 0.5% 时为 {flex_half}。** '
                    '风险 1% 时，只要当天头两笔都亏，加上成本就是 2.1%，考核随即结束；风险 0.5% 时，一天三笔全亏也碰不到上限。'
                    f'但风险并不是越低越好：考核限时 30 天时，可能来不及达到盈利目标。Bulenox Option 2（$50K）的通过率就从 {option} 降到 {option_half}。',
            head='| 考核 | 风险 1% | 风险 0.5% | 规则 | 官方页面（查阅日期） |', words=in_chinese, day=str,
            changes='| 生效日期 | 变化 | 单笔风险 | 之前 | 现在 |', what='what_zh', colon='：', source='来源'),
    }
    for name, words in languages.items():
        text = (ROOT / name).read_text(encoding='utf-8')
        if f' {len(rules)} ' not in text.split('<!--')[0]:
            sys.exit(f'{name} does not say that there are {len(rules)} challenges')
        (ROOT / words['picture']).write_text(chart(drawn, *words['texts']), encoding='utf-8')
        table = [words['head'], '|---|---:|---:|---|---|'] + [
            f"| {c['name'].replace('$', '&#36;')}{' \\*' if c.get('open_profit') else ''}{' †' if c.get('daily_pause') else ''} | {odds[c['id']][0]} | {odds[c['id']][1]} | {words['words'](c)} | [{words['day'](c['read'])}]({c['source']}) |" for c in by_odds]
        rows = [words['changes'], '|---|---|---:|---:|---:|']
        for now, old, new in pairs:
            day = words['day'](now['since'])
            what = f"**{now['name'][:-5]}**{words['colon']}{now[words['what']]} ([{words['source']}]({now['source']}))"
            for risk in now['risks']:
                before, after = (percent(ends(count[risk])[PASSED], count[risk]) for count in (old, new))
                rows.append(f'| {day} | {what} | {risk:g}% | {before} | {after} |')
                day = what = ''
        text = put(text, 'picture', f"<img src='{words['picture']}' width='860' alt='{words['alt']}'>\n\n{words['finding'].replace('$', '&#36;')}")
        text = put(text, 'table', '\n'.join(table))
        text = put(text, 'change', '\n'.join(rows).replace('$', '&#36;'))
        (ROOT / name).write_text(text, encoding='utf-8')


if __name__ == '__main__':
    main()
