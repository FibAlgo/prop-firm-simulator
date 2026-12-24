#!/usr/bin/env python3
"""Prop firm simulator: how often would your trading pass each challenge?

    python prop_firm_simulator.py --win 45 --rr 1.5 --risk 1 0.5
    python prop_firm_simulator.py ftmo topstep --details

Plays every challenge in rules.json 10,000 times with random trades and shows how many attempts pass, side by side for each risk per
trade. Python 3.9 or newer, nothing to install. https://github.com/FibAlgo/prop-firm-simulator
"""
import argparse
import json
import math
import os
import sys
from bisect import bisect_left
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import islice
from pathlib import Path
from typing import NamedTuple

ATTEMPTS = 10_000
PATIENCE = 500  # trading days, about two years: then an attempt without a time limit is given up
PERCENT = 1_000_000  # one percent of the starting balance. Whole numbers, so that ten losses of 1% are exactly 10%
START = 100 * PERCENT
SEED = 10379
BITS = 0xFFFFFFFF
STEP = 0x6D2B79F5  # from one random number to the next
OPEN_PROFIT = 0x5BD1E995  # the open profit of a losing trade has random numbers of its own, so wins and losses stay the same
PASSED, MAX_LOSS, DAILY_LOSS, ONE_TRADE, NO_TIME = 'passed', 'maximum loss', 'daily loss limit', 'loss of one trade', 'out of time'


class Trader(NamedTuple):
    win: float = 45  # percent of the trades that win
    reward: float = 1.5  # what a win brings, in multiples of the risk
    trades: int = 3  # per day
    costs: float = 5  # commission, spread and slippage of one trade, in percent of the risk
    stop: int = 0  # no more trades that day after so many losses in a row, 0: never


def rounded(number):
    return math.floor(number + 0.5)


def random_number(state):
    """From 0 to 2 ** 32 - 1 (mulberry32), the same as on fibalgo.com/tools/prop-firm-simulator, so the page and this script agree"""
    t = ((state ^ (state >> 15)) * (state | 1)) & BITS
    t = ((t + (((t ^ (t >> 7)) * (t | 61)) & BITS)) & BITS) ^ t
    return t ^ (t >> 14)


def random_trades(state, win):
    """The trades of one phase of one attempt, without end: 1 is a win, 0 is a loss."""
    lucky = rounded(win / 100 * 2 ** 32)
    while True:
        state = (state + STEP) & BITS
        yield random_number(state) < lucky


def reach(drift, up, down):
    """The chance that a random walk makes `up` before it loses `down`, both in multiples of the risk"""
    if down <= 0:
        return 0
    if abs(drift) < 1e-9:
        return down / (up + down)
    if drift < 0:
        return math.exp(drift * up) * math.expm1(drift * down) / math.expm1(drift * (up + down))
    return math.expm1(-drift * down) / math.expm1(-drift * (up + down))


def win_chance(drift, reward, down, trail, until):
    """The chance that an open trade reaches its target, all distances in multiples of the risk.

    It may fall by `down`, to its stop or to a limit. A limit that follows open profit stays `trail` below the highest point of the
    trade and stops when the trade is up by `until`. Both are infinite if there is no such limit.
    """
    start, end = trail - down, min(reward, until)  # the limit is higher than `down` below the entry from `start` on, and moves until `end`
    if start >= end:
        return reach(drift, reward, down)
    falls = 1 / trail if abs(drift) < 1e-9 else drift / math.expm1(min(drift * trail, 700))  # by `trail`, for each new high of 1
    return reach(drift, start, down) * math.exp((start - end) * falls) * reach(drift, reward - end, trail)


def open_trades(win, reward):
    """What happens while a trade is open: it walks at random from the entry to the stop or to the target.

    Returns the drift with which `win` percent of the trades reach the target, and how far the losing ones got before: minus the
    chance of 0, 1, 2 ... 400 parts in 400 of the way to the target.
    """
    win = min(win / 100, 1 - 1e-9)
    low, high = -1000, 1000
    for _ in range(100):
        drift = (low + high) / 2
        low, high = (drift, high) if reach(drift, reward, 1) < win else (low, drift)
    way = [reward * i / 400 for i in range(401)]
    return drift, [-reach(drift, m, 1) * (1 - reach(drift, reward - m, 1 + m)) / (1 - win) for m in way]


def player(rules, trader, risk):
    """A function that plays one attempt and returns how it ended and how many trading days it took."""
    stake = rounded(risk * PERCENT)
    cost = rounded(stake * trader.costs / 100)
    gain, loss, per_day = rounded(stake * trader.reward) - cost, stake + cost, trader.trades
    whole_day = [wins * gain - (per_day - wins) * loss for wins in range(per_day + 1)]
    best_case, worst_case = per_day * max(gain, 0), per_day * loss
    targets = [rounded(target * PERCENT) for target in rules['targets']]
    limit = rounded(rules['max_loss'] * PERCENT)
    stop = rounded(rules['stops_at'] * PERCENT) if 'stops_at' in rules else math.inf
    after_open, after_day = rules.get('trailing') == 'open', rules.get('trailing') == 'day'
    after_trade = after_open or rules.get('trailing') == 'trade'
    inside = after_open or rules.get('open_losses')  # also play what happens while a trade is open
    if inside:
        drift, got_so_far = open_trades(trader.win, trader.reward)
        way = [rounded(stake * trader.reward * i / 400) for i in range(401)]
        trail = limit / stake if after_open else math.inf
        follows = trail < 1 + trader.reward  # a trade can raise the limit above its own stop
    daily, of_opening = rules.get('daily_loss', 0), rules.get('daily_from') == 'opening'
    pauses = {True: math.inf, 'once': 1}.get(rules.get('daily_pause'), 0)  # how many times the daily limit only ends the day
    day_counts = rounded(rules['daily_profit'] * PERCENT) if 'daily_profit' in rules else math.inf
    trade_loss, best_day, of_winning_days = rules.get('trade_loss', 0), rules.get('best_day', 0), rules.get('best_day_of') == 'winning_days'
    if loss * 100 < (START - limit) * trade_loss:
        trade_loss = 0  # no trade can ever lose that much
    stop_after = trader.stop or math.inf
    min_days = rules.get('min_days') or rules.get('profitable_days') or 1
    max_days = rules.get('max_days', PATIENCE)

    def play(luck):
        duration = 0
        for (state, trades, more), target in zip(luck, targets):
            balance = highest = best = now = losses = 0  # balance: above or below the start
            hits = not_counted = winning_days = 0  # days stopped at the daily limit, profit above day_counts, profit of the winning days
            floor, end = -limit, NO_TIME
            for day in range(1, max_days + 1):
                if len(trades) < now + per_day:
                    trades.extend(islice(more, 50 * per_day))
                opening = balance
                day_floor = opening - (START + opening if of_opening else START) * daily / 100 if daily else -math.inf
                ceiling = min(target - 1, highest) if after_trade else target - 1
                if opening - worst_case > floor and opening - worst_case > day_floor and opening + best_case <= ceiling and not trade_loss and not trader.stop:
                    # Nothing can end today, whatever the order of the trades.
                    wins = trades.count(1, now, now + per_day)
                    balance += whole_day[wins]
                    losses += per_day - wins
                    now += per_day
                else:
                    streak = 0  # losses in a row today
                    for won in trades[now:now + per_day]:
                        now += 1
                        before = balance
                        if inside:
                            room = balance - max(floor, day_floor)
                            if room <= cost + 1 and day_floor > floor:
                                break  # Not even the costs fit into today's limit. The trader waits for tomorrow.
                            if won and (room < loss or follows):
                                # The trade ends as soon as it touches the limit, even if it would have won later.
                                chance = win_chance(drift, trader.reward, min(1, (room - cost) / stake), trail, (stop + limit - balance + cost) / stake)
                                won = random_number((state + now * STEP) & BITS) < chance * 2 ** 32
                                if not won and room >= loss:
                                    floor = balance - loss  # the limit had followed the trade up
                        streak = 0 if won else streak + 1
                        balance += gain if won else -loss
                        top = balance
                        if after_open and not won:
                            losses += 1
                            top = before - cost + way[bisect_left(got_so_far, -random_number((state + OPEN_PROFIT + losses * STEP) & BITS) / 2 ** 32)]
                        if after_trade and top > highest:
                            highest = top
                            floor = max(floor, min(stop, highest - limit))
                        if inside and hits < pauses and balance < day_floor:
                            balance = math.floor(day_floor)  # The firm closes the trade at the daily limit.
                        if balance <= floor:
                            end = MAX_LOSS
                        elif balance <= day_floor and hits >= pauses:
                            end = DAILY_LOSS
                        elif trade_loss and before - balance >= (START + before) * trade_loss / 100:
                            end = ONE_TRADE
                        elif balance <= day_floor:
                            hits += 1
                            break  # No more trades today.
                        elif balance >= target and balance - not_counted - max(0, balance - opening - day_counts) >= target:
                            profit = winning_days + max(0, balance - opening) if of_winning_days else balance
                            if best_day and max(best, balance - opening) * 100 > profit * best_day:
                                break  # The best day is still too large a part of the profit. No more trades today.
                            end = PASSED
                        elif streak >= stop_after:
                            break  # The trader's own rule: no more trades today.
                        else:
                            continue
                        break
                    if end != NO_TIME:
                        break
                today = balance - opening
                best = max(best, today)
                if today > 0:
                    winning_days += today
                    not_counted += max(0, today - day_counts)
                if after_day and balance > highest:
                    highest = balance
                    floor = min(stop, highest - limit)
            duration += max(day, min_days)
            if end != PASSED:
                return end, duration
        return PASSED, duration

    return play


def play_some(job):
    challenges, trader, risks, first, last = job
    players = [player(rules, trader, risk) for rules in challenges for risk in risks]
    counts = [Counter() for _ in players]
    phases = max(len(rules['targets']) for rules in challenges)
    for attempt in range(first, last):
        # Every challenge and every risk meets the same wins and losses, so only the rules make the difference.
        states = [((attempt * 4 + phase) * 0x9E3779B1 + SEED) & BITS for phase in range(phases)]
        luck = [(state, bytearray(), random_trades(state, trader.win)) for state in states]
        for play, count in zip(players, counts):
            count[play(luck)] += 1
    return counts


def simulate(challenges, trader=Trader(), risks=(1, 0.5), attempts=ATTEMPTS, progress=None):
    """For each challenge a list with one Counter per risk: {(how it ended, trading days): attempts}."""
    steps = [*range(0, attempts, 100), attempts]
    jobs = [(challenges, trader, risks, first, last) for first, last in zip(steps, steps[1:])]
    totals = [Counter() for _ in range(len(challenges) * len(risks))]
    with ProcessPoolExecutor(min(8, os.cpu_count() or 1)) as pool:
        for done, counts in enumerate(pool.map(play_some, jobs), 1):
            for total, count in zip(totals, counts):
                total.update(count)
            if progress:
                progress(done / len(jobs))
    return [totals[i:i + len(risks)] for i in range(0, len(totals), len(risks))]


def ends(count):
    """How many attempts ended in which way"""
    result = Counter()
    for (end, _), attempts in count.items():
        result[end] += attempts
    return result


def half_within(count):
    """The trading days in which half of the passes were done, None without a pass"""
    left = math.ceil(ends(count)[PASSED] / 2)
    for days, attempts in sorted((days, attempts) for (end, days), attempts in count.items() if end == PASSED):
        left -= attempts
        if left <= 0:
            return days


def percent(attempts, count):
    share = 100 * attempts / sum(count.values())
    return '<1%' if share < 1 else '>99%' if share > 99 else f'{rounded(share)}%'


def in_words(rules):
    trailing = {'day': ', trailing at the end of the day', 'trade': ', trailing after every trade',
                'open': ', trailing with open profit too'}.get(rules.get('trailing'), '')
    if 'stops_at' in rules:
        trailing += f" up to {rules['stops_at']:g}% above the start" if rules['stops_at'] else ' up to the start'
    words = ['target ' + ', then '.join(f'{target:g}%' for target in rules['targets']), f"maximum loss {rules['max_loss']:g}%{trailing}"]
    if rules.get('daily_loss'):
        words.append(f"daily loss limit {rules['daily_loss']:g}%" + (" of the day's opening balance" if rules.get('daily_from') == 'opening' else '')
                     + {True: ', which only ends the day', 'once': ', which ends the challenge the second time'}.get(rules.get('daily_pause'), ''))
    whole = ' of all winning days' if rules.get('best_day_of') == 'winning_days' else ''
    for field, text in (('daily_profit', 'at most {:g}% profit of one day counts'), ('trade_loss', 'one trade that loses {:g}% ends it'),
                        ('best_day', 'best day at most {:g}% of the profit' + whole),
                        ('min_days', 'at least {} trading days'), ('profitable_days', 'at least {} profitable days'), ('max_days', 'at most {} trading days')):
        if field in rules:
            words.append(text.format(rules[field]))
    return '; '.join(words)


def load(path):
    try:
        challenges = json.loads(Path(path).read_text(encoding='utf-8'))
    except FileNotFoundError:
        sys.exit(f'{path} is missing. Keep it next to prop_firm_simulator.py, or name your own file with --rules.')
    except ValueError as error:
        sys.exit(f'{path} is not valid JSON: {error}')
    for rules in challenges:
        rules.setdefault('name', rules.get('id', 'Your challenge'))
        if not rules.get('targets') or len(rules['targets']) > 4 or not rules.get('max_loss'):
            sys.exit(f"{path}: {rules['name']} needs \"targets\", a list of one to four numbers, and \"max_loss\"")
    return challenges


def between(low, high, kind=float):
    def number(text):
        value = kind(text)
        if not low <= value <= high:
            raise argparse.ArgumentTypeError(f'{text} is not between {low} and {high}')
        return value
    return number


def main():
    you = Trader()
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('firms', nargs='*', help='only challenges with one of these words in their name, for example: ftmo topstep')
    parser.add_argument('--win', type=between(0, 100), default=you.win, help='percent of your trades that win (default %(default)s)')
    parser.add_argument('--rr', type=between(0.01, 100), default=you.reward, help='average win divided by average loss (default %(default)s)')
    parser.add_argument('--risk', type=between(0.01, 100), nargs='+', default=[1, 0.5], help='percent of the starting balance per trade, one or more (default 1 0.5)')
    parser.add_argument('--trades', type=between(1, 100, int), default=you.trades, help='trades per day (default %(default)s)')
    parser.add_argument('--costs', type=between(0, 100), default=you.costs, help='commission, spread and slippage of a trade in percent of its risk (default %(default)s)')
    parser.add_argument('--stop-after', type=between(1, 100, int), default=you.stop, metavar='LOSSES', help='stop for the day after this many losses in a row (default: never)')
    parser.add_argument('--open-losses', action='store_true', help='also count the open loss of every trade, in all challenges')
    parser.add_argument('--attempts', type=between(1, 1_000_000, int), default=ATTEMPTS, help='attempts per challenge (default %(default)s)')
    parser.add_argument('--details', action='store_true', help="also show the rules, the firm's page and how the attempts ended")
    parser.add_argument('--rules', default=Path(__file__).with_name('rules.json'), help='a file with your own challenges')
    args = parser.parse_args()

    challenges = load(args.rules)
    if args.firms:
        everything, challenges = challenges, [c for c in challenges if any(word.lower() in c['name'].lower() for word in args.firms)]
        if not challenges:
            sys.exit('No challenge has that name. There are:\n  ' + '\n  '.join(c['name'] for c in everything))

    if args.open_losses:
        challenges = [{**c, 'open_losses': True} for c in challenges]

    def progress(part):
        print(f'\r{part:4.0%}' if part < 1 else '\r    \r', end='', file=sys.stderr, flush=True)

    trader = Trader(args.win, args.rr, args.trades, args.costs, args.stop_after)
    results = simulate(challenges, trader, args.risk, args.attempts, progress if sys.stderr.isatty() else None)
    table = sorted(zip(challenges, results), key=lambda row: -ends(row[1][0])[PASSED])

    print(f'{trader.win:g}% of the trades win, a win makes {trader.reward:g} times the risk, {trader.trades} trades a day, costs take {trader.costs:g}% of the risk.'
          + (f' No more trades that day after {trader.stop} loss{"es in a row" * (trader.stop > 1)}.' if trader.stop else '')
          + (' Open losses count.' if args.open_losses else ''))
    print(f'How many of {args.attempts:,} attempts pass:\n')
    marked = [c.get('trailing') == 'open' and not args.open_losses for c, _ in table]
    names = [c['name'] + ' *' * mark for (c, _), mark in zip(table, marked)]
    width = max(map(len, names))
    print(' ' * width + ''.join(f'{f"{risk:g}% risk":>12}' for risk in args.risk))
    for name, (rules, counts) in zip(names, table):
        print(name.ljust(width) + ''.join(f'{percent(ends(count)[PASSED], count):>12}' for count in counts))
        if args.details:
            print('  ' + in_words(rules) + '.' + (' ' + rules['note'] if 'note' in rules else ''))
            for risk, count in zip(args.risk, counts):
                ways = ends(count)
                parts = [f'{percent(n, count)} {end}' for end, n in ways.most_common() if end != PASSED]
                if ways[PASSED]:
                    parts.insert(0, f'{percent(ways[PASSED], count)} passed, half of them within {half_within(count)} trading day{"s" * (half_within(count) > 1)}')
                print(f'  {risk:g}% risk: ' + ', '.join(parts))
            if 'source' in rules:
                print(f"  Read on {rules.get('read', 'an unknown day')}: {rules['source']}")
            print()
    print()
    if any(marked):
        print('* Open profit raises this limit, so open profit and open losses are counted here. --open-losses counts open losses everywhere.')
    print('The odds follow from your numbers and the rules. They are not a promise, and prices and payout rules are not in them.')
    days = sorted(c['read'] for c in challenges if 'read' in c)
    if days:
        print(f'Oldest reading of the rules: {days[0]}. Firms change them, so open the firm\'s page before you pay (--details shows it).')


if __name__ == '__main__':
    main()
