"""python -m unittest"""
import datetime
import math
import random
import unittest
from pathlib import Path

from coin_contest import CONTESTS, play, tenth_place
from prop_firm_simulator import DAILY_LOSS, MAX_LOSS, NO_TIME, ONE_TRADE, PASSED, Trader, ends, half_within, load, rounded, simulate

TREND, COIN, BIG = (Trader(45, 1.5, 3, 5), 1), (Trader(50, 1, 3, 0), 1), (Trader(38, 2.2, 2, 4), 3)
# How 10,000 attempts end in the code of fibalgo.com/tools/prop-firm-simulator, for every kind of rule:
# rules, trader and risk, (passed, maximum loss, daily loss, one trade, out of time), half of the passes within so many trading days
PAGE = [
    (dict(targets=[10, 5], max_loss=10, daily_loss=5, min_days=4), TREND, (5938, 4062, 0, 0, 0), 29),
    (dict(targets=[10, 5], max_loss=10, daily_loss=5, min_days=4), COIN, (3332, 6668, 0, 0, 0), 40),
    (dict(targets=[10], max_loss=10, trailing='day', daily_loss=3, best_day=50), COIN, (1190, 44, 8766, 0, 0), 10),
    (dict(targets=[6], max_loss=4, trailing='day', stops_at=0, best_day=55, min_days=2), TREND, (3745, 6255, 0, 0, 0), 7),
    (dict(targets=[6], max_loss=4, trailing='trade', max_days=21), (TREND[0], 0.5), (3184, 5056, 0, 0, 1760), 12),
    (dict(targets=[12], max_loss=12, daily_loss=2, daily_from='opening'), TREND, (765, 0, 9235, 0, 0), 7),
    (dict(targets=[10, 5], max_loss=8, daily_loss=5, daily_from='opening', trade_loss=3, profitable_days=3), BIG, (830, 0, 204, 8966, 0), 6),
    (dict(targets=[6, 6, 6], max_loss=5), TREND, (2081, 7919, 0, 0, 0), 23),
    (dict(targets=[6], max_loss=4, trailing='day', stops_at=0, daily_loss=2.2, best_day=30, max_days=42), COIN, (1174, 3684, 5096, 0, 46), 14),
    (dict(targets=[6], max_loss=4, trailing='day', stops_at=0.2), COIN, (2965, 7035, 0, 0, 0), 6),
]
INTRADAY = dict(targets=[6], max_loss=5, trailing='open', max_days=21)
END_OF_DAY = dict(targets=[6], max_loss=5, trailing='day', max_days=21, open_losses=True)
# More kinds of rules, counted by a second program: rules, risk, passed
MORE = [
    (dict(targets=[6], max_loss=4, trailing='day', stops_at=0, daily_loss=2, daily_pause='once'), 1, 3266),
    (dict(targets=[6], max_loss=4, trailing='day', stops_at=0, daily_loss=2, daily_pause=True), 1, 4150),
    (dict(targets=[10], max_loss=6, daily_loss=4, daily_profit=4), 1, 5705),
    (dict(targets=[10], max_loss=6, trailing='day', stops_at=0, daily_loss=3, best_day=50, best_day_of='winning_days'), 0.5, 5348),
    (INTRADAY, 1, 3549),
    (INTRADAY, 0.5, 3332),
    (INTRADAY, 2, 2679),
    ({**INTRADAY, 'max_loss': 4}, 1, 2520),
    ({**INTRADAY, 'max_loss': 3}, 1, 1494),
    (END_OF_DAY, 1, 4449),
    ({**END_OF_DAY, 'daily_loss': 2.2, 'daily_pause': True}, 1, 4440),
]
RULES = {'name', 'targets', 'max_loss', 'trailing', 'stops_at', 'daily_loss', 'daily_from', 'daily_pause', 'daily_profit', 'trade_loss', 'best_day',
         'best_day_of', 'min_days', 'profitable_days', 'max_days', 'open_losses', 'note', 'source', 'read'}


class Simulator(unittest.TestCase):
    def test_same_as_the_page(self):
        for rules, (trader, risk), result, half in PAGE:
            with self.subTest(rules=rules, trader=trader, risk=risk):
                [[count]] = simulate([rules], trader, [risk])
                self.assertEqual(tuple(ends(count)[end] for end in (PASSED, MAX_LOSS, DAILY_LOSS, ONE_TRADE, NO_TIME)), result)
                self.assertEqual(half_within(count), half)

    def test_fair_coin(self):
        """Without costs, a coin reaches +a before -b with the odds b / (a + b)."""
        for target, limit in ((10, 10), (5, 10), (6, 4)):
            [[count]] = simulate([dict(targets=[target], max_loss=limit)], Trader(50, 1, 3, 0), [1])
            self.assertAlmostEqual(ends(count)[PASSED] / 10_000, limit / (target + limit), delta=0.015)

    def test_highest_point(self):
        """Without costs, a coin makes +a before it falls b below its highest point, open profit included, with the odds e ** (-a / b), whatever the risk."""
        for limit in (3, 4, 5):
            for count in simulate([dict(targets=[6], max_loss=limit, trailing='open')], Trader(50, 1, 3, 0), [1, 2, 3])[0]:
                self.assertAlmostEqual(ends(count)[PASSED] / 10_000, math.exp(-6 / limit), delta=0.015)

    def test_any_win_rate(self):
        for win in (0, 1, 99, 100):
            for reward in (0.01, 100):
                [[count]] = simulate([INTRADAY], Trader(win, reward), [1], 20)
                self.assertEqual(sum(count.values()), 20)

    def test_more_rules(self):
        for rules, risk, passed in MORE:
            with self.subTest(rules=rules, risk=risk):
                [[count]] = simulate([rules], TREND[0], [risk])
                self.assertEqual(ends(count)[PASSED], passed)

    def test_contest(self):
        """The contests in README.md at 0.75%, 1%, 1.5%, 2% and 3% risk, counted by a second program"""
        counted = (1, 65, 878, 999, 1154), (267, 1106, 2947, 1083, 1157), (267, 1106, 2947, 4000, 4138), (6699, 5904, 4950, 1940, 1799)
        contests = load(Path(__file__).with_name('contest.json'))
        self.assertEqual(len(contests), len(counted))
        for rules, passed in zip(contests, counted):
            with self.subTest(contest=rules['name']):
                self.assertLessEqual(set(rules), RULES)
                self.assertEqual(tuple(ends(count)[PASSED] for count in simulate([rules], TREND[0], (0.75, 1, 1.5, 2, 3))[0]), passed)

    def test_coin_contest(self):
        """Contests full of coins: both README files say what coin_contest.py gives, and a second program and random coins agree."""
        coin = Trader(50, 1)
        texts = [Path(__file__).with_name(name).read_text(encoding='utf-8') for name in ('README.md', 'README.zh-CN.md')]
        for (month, entered, days, real), tenth in zip(CONTESTS, (12.7, 11.6, 13.8, 12.7, 12.7, 13.8)):
            coins = play(coin, 1, days)
            with self.subTest(month=month):
                self.assertEqual(round(tenth_place(coins, entered), 1), tenth)
                self.assertLess(sum(chance for profit, chance in coins.items() if profit >= 44), 0.001)
                for text in texts:
                    self.assertIn(f'| {entered} | {real:+.1f}% | {tenth:+.1f}% |', text)
        coins = play(coin, 1, 22)
        low, high = (f'{tenth_place(coins, 438, chance):+.1f}%' for chance in (0.95, 0.05))
        self.assertIn(f'between {low} and {high}', texts[0])
        self.assertIn(f'{low} 到 {high}', texts[1])
        self.assertAlmostEqual(sum(chance for profit, chance in coins.items() if profit > 0.505), 0.35, delta=0.001)
        self.assertAlmostEqual(sum(play(coin, 2, 22).values()), 0.006, delta=0.001)
        luck, good = random.Random(438), 0
        for _ in range(20_000):
            balance = 0
            for _ in range(66):
                balance += 0.95 if luck.random() < 0.5 else -1.05
                if balance < -9.999:
                    break
            good += balance > 10.6
        self.assertAlmostEqual(good / 20_000, sum(chance for profit, chance in coins.items() if profit > 10.6), delta=0.006)

    def test_by_hand(self):
        """Three trades a day. Every trade wins 2%, or every trade loses 1%."""
        wins, loses = Trader(100, 2, 3, 0), Trader(0, 2, 3, 0)
        for rules, trader, end, days in (
                (dict(targets=[10], max_loss=5), wins, PASSED, 2),
                (dict(targets=[10], max_loss=5, daily_profit=4), wins, PASSED, 3),
                (dict(targets=[10], max_loss=5), loses, MAX_LOSS, 2),
                (dict(targets=[10], max_loss=5), loses._replace(stop=2), MAX_LOSS, 3),
                (dict(targets=[10], max_loss=5), loses._replace(stop=1), MAX_LOSS, 5),
                (dict(targets=[10], max_loss=5, daily_loss=2), loses, DAILY_LOSS, 1),
                (dict(targets=[10], max_loss=5, daily_loss=2, daily_pause='once'), loses, DAILY_LOSS, 2),
                (dict(targets=[10], max_loss=5, daily_loss=2, daily_pause=True), loses, MAX_LOSS, 3)):
            with self.subTest(rules=rules):
                [[count]] = simulate([rules], trader, [1], 100)
                self.assertEqual(count, {(end, days): 100})

    def test_pause_is_no_help(self):
        """A daily limit that only ends the day gives no advantage over no daily limit, give or take chance."""
        rules = dict(targets=[6], max_loss=4, trailing='day', stops_at=0)
        free, *paused = simulate([rules, *({**rules, 'daily_loss': limit, 'daily_pause': True} for limit in (2, 2.6))], TREND[0], (0.5, 1, 1.5, 2))
        for counts in paused:
            for count, without in zip(counts, free):
                self.assertLessEqual(ends(count)[PASSED], ends(without)[PASSED] + 150)

    def test_stop(self):
        """No more trades that day after two losses in a row, counted by a second program"""
        swing = dict(targets=[10, 6], max_loss=10, daily_loss=3, min_days=4)
        topstep = dict(targets=[6], max_loss=4, trailing='day', stops_at=0, best_day=55, min_days=2)
        for rules, risk, passed in ((swing, 1, 5795), (swing, 1.25, 5219), (swing, 1.5, 531), (topstep, 1, 3733)):
            with self.subTest(rules=rules, risk=risk):
                [[count]] = simulate([rules], Trader(stop=2), [risk])
                self.assertEqual(ends(count)[PASSED], passed)

    def test_rules_file(self):
        challenges = load(Path(__file__).with_name('rules.json'))
        self.assertEqual(len({c['id'] for c in challenges}), len(challenges))
        for c in challenges:
            with self.subTest(challenge=c['id']):
                self.assertLessEqual(set(c), RULES | {'id'})
                self.assertIn(c.get('trailing'), (None, 'day', 'trade', 'open'))
                self.assertIn(c.get('daily_from'), (None, 'opening'))
                self.assertIn(c.get('daily_pause'), (None, True, 'once'))
                self.assertTrue(c['source'].startswith('https://'))
                self.assertLessEqual(datetime.date.fromisoformat(c['read']), datetime.date.today() + datetime.timedelta(days=1))

    def test_rule_changes(self):
        changes = load(Path(__file__).with_name('rule_changes.json'))
        self.assertEqual(len(changes) % 2, 0)
        for before, now in zip(changes[::2], changes[1::2]):
            with self.subTest(change=now['name']):
                self.assertEqual(before['name'].replace(', before', ', now'), now['name'])
                self.assertTrue(now['name'].startswith(now['firm'] + ' '))
                self.assertIn(now['change'], ('stricter', 'looser'))
                self.assertLessEqual({'since', 'what', 'what_zh', 'source', 'read'}, set(now))
                self.assertLessEqual(set(before), RULES)
                self.assertLessEqual(set(now), RULES | {'firm', 'change', 'since', 'what', 'what_zh', 'short', 'short_zh', 'source_before'})

    def test_pass_rates(self):
        """The firms' own pass rates next to a coin: both README files say what pass_rates.json gives."""
        challenges = load(Path(__file__).with_name('pass_rates.json'))
        english, chinese = (Path(__file__).with_name(name).read_text(encoding='utf-8') for name in ('README.md', 'README.zh-CN.md'))
        odds = {(5, False): {}, (10, False): {}, (5, True): {}}
        for (costs, open_losses), firms in odds.items():
            played = simulate([{**c, 'open_losses': open_losses} for c in challenges], Trader(50, 1, costs=costs), [1, 0.5])
            for c, counts in zip(challenges, played):
                self.assertLessEqual(set(c), RULES | {'firm', 'period', 'passed', 'passed_source', 'coin_risk', 'more_sources'})
                count = counts[[1, 0.5].index(c.get('coin_risk', 1))]
                firms.setdefault((c['firm'], c['passed']), []).append(100 * ends(count)[PASSED] / sum(count.values()))
        for (firm, passed), coin in odds[5, False].items():
            low, high = rounded(min(coin)), rounded(max(coin))
            coin = f'{low}%' if low == high else f'{low}–{high}%'
            for text in (english, chinese):
                with self.subTest(firm=firm):
                    self.assertRegex(text, rf'\| {firm}[,，].*\[{passed:.1f}%\].* \| {coin}[^|]*\|')
        for shares in ([c['passed'] for c in challenges], *([share for coin in firms.values() for share in coin] for firms in odds.values())):
            low, high = rounded(min(shares)), rounded(max(shares))
            self.assertIn(f'{low}% to {high}%', english)
            self.assertIn(f'{low}% 到 {high}%', chinese)


if __name__ == '__main__':
    unittest.main()
