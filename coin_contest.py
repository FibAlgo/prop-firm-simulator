#!/usr/bin/env python3
"""What if everyone in a trading contest flipped a coin?

    python coin_contest.py
    python coin_contest.py --risk 2
    python coin_contest.py --entered 1000 --days 10 --daily-loss 5

Shows what tenth place takes if everyone in a contest flips a coin for every trade, next to the real tenth place of six contests.
Follows every possible number of wins and losses with its exact chance, without random numbers. Needs prop_firm_simulator.py next to
it and Python 3.9 or newer, nothing to install. https://github.com/FibAlgo/prop-firm-simulator
"""
import argparse
import math
from collections import Counter

from prop_firm_simulator import Trader, between, open_trades, reach

COIN = Trader(50, 1)  # half of the trades win, a win is as large as a loss, 3 trades a day, costs take 5% of the risk
# Free contests of one prop firm in 2026: month, traders who entered, weekdays, profit of the real tenth place in percent
CONTESTS = [('June', 414, 22, 20.954), ('July', 351, 23, 9.133), ('August', 476, 21, 1.798), ('September', 392, 22, 1.942),
            ('October', 438, 22, 0.505), ('November', 551, 21, 5.632)]
TINY = 1e-9


def play(trader, risk, days, daily_loss=4, max_loss=10):
    """{profit in percent: chance} at the end of the contest. Accounts that a loss limit has ended are not in it."""
    cost = risk * trader.costs / 100
    gain, loss = risk * trader.reward - cost, risk + cost
    drift, _ = open_trades(trader.win, trader.reward)
    accounts = {(0, 0): 1}  # (wins, losses) so far: chance
    for _ in range(days):
        evening = Counter()
        for (won, lost), chance in accounts.items():
            total = 100 - max_loss
            today = (100 + won * gain - lost * loss) * (1 - daily_loss / 100)
            now = {(won, lost): chance}
            for _ in range(trader.trades):
                then = Counter()
                for (wins, losses), part in now.items():
                    room = 100 + wins * gain - losses * loss - cost - max(total, today)  # an open trade may fall this far
                    if room < TINY and today > total:
                        then[wins, losses] += part  # not even the costs fit into today's limit: no more trades until tomorrow
                        continue
                    win = trader.win / 100
                    if room > risk + TINY:
                        then[wins, losses + 1] += part * (1 - win)
                    else:  # a trade that touches the limit ends the account, even if it would have won later
                        win = min(win, reach(drift, trader.reward, room / risk))
                    then[wins + 1, losses] += part * win
                now = then
            evening.update(now)
        accounts = {score: chance for score, chance in evening.items() if chance > 1e-12}
    profits = Counter()
    for (wins, losses), chance in accounts.items():
        profits[round(wins * gain - losses * loss, 6)] += chance
    return profits


def tenth_place(profits, entered, chance=0.5):
    """The profit that the tenth best of `entered` such accounts reaches with this chance, None if fewer than ten are left"""
    better = 0
    for profit in sorted(profits, reverse=True):
        better = min(1, better + profits[profit])  # the chance of one account to end with this profit or more
        fewer = sum(math.comb(entered, n) * better ** n * (1 - better) ** (entered - n) for n in range(10))
        if 1 - fewer >= chance:
            return profit


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--risk', type=between(0.01, 100), default=1, help='percent of the starting balance per trade (default %(default)s)')
    parser.add_argument('--trades', type=between(1, 20, int), default=COIN.trades, help='trades per day (default %(default)s)')
    parser.add_argument('--costs', type=between(0, 100), default=COIN.costs, help='costs of a trade in percent of its risk (default %(default)s)')
    parser.add_argument('--win', type=between(0, 100), default=COIN.win, help='percent of the trades that win (default %(default)s, a coin)')
    parser.add_argument('--rr', type=between(0.01, 100), default=COIN.reward, help='average win divided by average loss (default %(default)s)')
    parser.add_argument('--daily-loss', type=between(0.01, 100), default=4, help="daily loss limit in percent of the day's opening balance (default %(default)s)")
    parser.add_argument('--max-loss', type=between(0.01, 100), default=10, help='loss limit in total (default %(default)s)')
    parser.add_argument('--entered', type=between(10, 1_000_000, int), help='your own contest: how many traders enter')
    parser.add_argument('--days', type=between(1, 100, int), default=22, help='your own contest: trading days (default %(default)s)')
    args = parser.parse_args()

    trader = Trader(args.win, args.rr, args.trades, args.costs)
    print(f'{trader.win:g}% of the trades win, a win makes {trader.reward:g} times the risk, {trader.trades} trades a day, {args.risk:g}% risk, costs take {trader.costs:g}% of the risk.')
    print(f'A loss of {args.daily_loss:g}% in a day or {args.max_loss:g}% in total ends an account. Open losses count.\n')
    print(f'{"":<10}{"":>8}{"real":>14}{"tenth place if":>21}{"":>20}{"one of them":>14}{"ended by":>11}')
    print(f'{"":<10}{"entered":>8}{"tenth place":>14}{"all did this":>21}{"9 times in 10":>20}{"gets there":>14}{"a limit":>11}')
    for name, entered, days, real in [('Yours', args.entered, args.days, None)] if args.entered else CONTESTS:
        profits = play(trader, args.risk, days, args.daily_loss, args.max_loss)
        low, middle, high = (tenth_place(profits, entered, chance) for chance in (0.95, 0.5, 0.05))
        print(f'{name:<10}{entered:>8}' + (f'{real:>+13.1f}%' if real else ' ' * 14)
              + ('fewer than 10 left'.rjust(21) if middle is None else f'{middle:>+20.1f}%')
              + ('' if low is None else f'{low:+.1f}% to {high:+.1f}%').rjust(20)
              + (f'{sum(chance for profit, chance in profits.items() if profit >= real):>14.1%}' if real else ' ' * 14)
              + f'{max(0, 1 - sum(profits.values())):>11.1%}')


if __name__ == '__main__':
    main()
