# Prop firm simulator

**English** · [简体中文](README.zh-CN.md)

Type your win rate and your risk per trade, and see how often you would pass 44 prop firm challenges: FTMO, Topstep, Apex, The5ers, FundingPips and seven more firms. One Python file, nothing to install. No Python? [Try one challenge at a time in your browser](https://fibalgo.com/tools/prop-firm-simulator?utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme-top).

<!-- short:start -->
- **At the six prop firms we could check, 9% to 36% of challenges are passed, depending on the firm. A simulated coin flip under the same rules passes 7% to 29%.** The first range comes from the firms' own pages. The overlap doesn't mean that traders are guessing. [Firm by firm](#traders-and-a-coin-flip)
- **A trader who makes money on average (45% wins, each win 1.5 times a loss, 3 trades a day) passes FundingPips' 1 Step Flex 8% of the time at 1% risk per trade, and 91% at 0.5%.** At 1% risk, two losses at the start of a day, with costs, already break its 2% daily limit. At 0.5%, even three losses in a day stay within it.
- **FTMO cut the daily loss limit of its 2-Step Swing account from 5% to 3% in some countries. At 1% risk per trade, that trader's odds of passing go from 59% to 6%. With a stop for the day after two losses, they stay at 58%.** With costs, three losses in one day take 3.15% and end the challenge. At 0.9% risk, the stop isn't needed: 61% either way. At 1.5%, it comes too late: two losses already break the limit, 5% either way. [Try it](#stop-after-two-losses) · [All 17 rule changes](rule-changes.md)

Apart from the firms' own pass rates, all odds here are simulated: 10,000 attempts each, 3 trades a day, costs of 5% of the risk, closed trades only. The trader is made up. The coin wins half of its trades, a win is as large as a loss, and it risks 1% (0.5% at Earn2Trade).
<!-- short:end -->

<!-- picture:start -->
<img src='odds.svg' width='860' alt='The same trader at 1% and at 0.5% risk per trade in 13 prop firm challenges'>

**Smaller is not always better.** Bulenox’s Option 2 (&#36;50K) ends after 30 days. At 0.5% risk, this trader often runs out of time and passes in 34% of the attempts. At 1% risk, it is 48%.
<!-- picture:end -->

## Run it

```text
git clone https://github.com/FibAlgo/prop-firm-simulator
cd prop-firm-simulator
python prop_firm_simulator.py --win 45 --rr 1.5 --risk 1 0.5
```

Python 3.9 or newer. All 44 challenges take about 10 to 20 seconds.

| Option | What it means | Default |
|---|---|---|
| `--win 45` | Percent of your trades that win | 45 |
| `--rr 1.5` | Your average win divided by your average loss, before costs | 1.5 |
| `--risk 1 0.5` | Percent of the starting balance you risk per trade, one or more values | 1 and 0.5 |
| `--trades 3` | Trades per day | 3 |
| `--costs 5` | Commission, spread and slippage of a trade, in percent of its risk | 5 |
| `--stop-after 2` | Stop for the day after this many losses in a row | never |
| `--details` | Also show the rules, the firm's page and how the attempts ended | |
| `--rules my.json` | [Your own challenges](#add-a-challenge) | `rules.json` |

To see only some firms, write their names first:

```text
$ python prop_firm_simulator.py "ftmo 1" --details
45% of the trades win, a win makes 1.5 times the risk, 3 trades a day, costs take 5% of the risk.
How many of 10,000 attempts pass:

                1% risk   0.5% risk
FTMO 1-Step         17%         76%
  target 10%; maximum loss 10%, trailing at the end of the day; daily loss limit 3%; best day at most 50% of the profit.
  1% risk: 17% passed, half of them within 7 trading days, 83% daily loss limit, <1% maximum loss
  0.5% risk: 76% passed, half of them within 47 trading days, 24% maximum loss
  Read on 2026-12-24: https://ftmo.com/en/trading-objectives/#1-step
```

## All 44 challenges

The trader is made up: 45% of the trades win, a win makes 1.5 times the risk, there are 3 trades a day, and costs take 5% of the risk. Sorted by the odds at 1% risk.

<!-- table:start -->
| Challenge | 1% risk | 0.5% risk | Rules | Firm’s page, read on |
|---|---:|---:|---|---|
| FundingPips 2 Step Flex | 64% | 85% | target 10%, then 8%; maximum loss 12%; daily loss limit 4% of the day's opening balance | [24 Dec 2026](https://fundingpips.com/trading-objectives) |
| FundedNext Stellar 2-Step | 61% | 80% | target 8%, then 5%; maximum loss 10%; daily loss limit 5%; at least 5 trading days | [24 Dec 2026](https://help.fundednext.com/en/articles/17255124-stellar-2-step-challenge) |
| FundingPips 2 Step Standard, 5% daily limit | 61% | 80% | target 8%, then 5%; maximum loss 10%; daily loss limit 5% of the day's opening balance; at least 3 trading days | [24 Dec 2026](https://fundingpips.com/trading-objectives) |
| The5ers High Stakes Classic, up to &#36;25K | 61% | 80% | target 8%, then 5%; maximum loss 10%; daily loss limit 5% of the day's opening balance; at least 3 profitable days | [24 Dec 2026](https://the5ers.com/high-stakes/) |
| FTMO 2-Step | 59% | 79% | target 10%, then 5%; maximum loss 10%; daily loss limit 5%; at least 4 trading days | [24 Dec 2026](https://ftmo.com/en/trading-objectives/#2-step) |
| City Traders Imperium 2-Step | 59% | 79% | target 10%, then 5%; maximum loss 10%; daily loss limit 5%; at least 3 profitable days | [24 Dec 2026](https://citytradersimperium.com/helpcenter/articles/12878066-2-step-challenge/) |
| Mubite Two-Step Pro with 10% add-on | 59% | 79% | target 10%, then 5%; maximum loss 10%; daily loss limit 5% of the day's opening balance; one trade that loses 3% ends it; at least 3 profitable days | [24 Dec 2026](https://mubite.com/en/challengeRules) |
| The5ers High Stakes New, up to &#36;25K | 59% | 79% | target 10%, then 5%; maximum loss 10%; daily loss limit 5% of the day's opening balance; at least 3 profitable days | [24 Dec 2026](https://the5ers.com/high-stakes/) |
| The5ers Hyper Growth † | 58% | 73% | target 10%; maximum loss 6% | [24 Dec 2026](https://the5ers.com/hyper-growth/) |
| The5ers High Stakes Classic, &#36;50K or &#36;100K | 52% | 71% | target 8%, then 5%; maximum loss 8%; daily loss limit 4% of the day's opening balance; at least 3 profitable days | [24 Dec 2026](https://the5ers.com/high-stakes/) |
| Mubite Two-Step Pro | 50% | 70% | target 10%, then 5%; maximum loss 8%; daily loss limit 5% of the day's opening balance; one trade that loses 3% ends it; at least 3 profitable days | [24 Dec 2026](https://mubite.com/en/challengeRules) |
| The5ers High Stakes New, &#36;50K or &#36;100K | 50% | 70% | target 10%, then 5%; maximum loss 8%; daily loss limit 4% of the day's opening balance; at least 3 profitable days | [24 Dec 2026](https://the5ers.com/high-stakes/) |
| Bulenox Option 2 &#36;50K † | 48% | 34% | target 6%; maximum loss 5%, trailing at the end of the day; at most 21 trading days | [24 Dec 2026](https://bulenox.com/help-center/qualification) |
| Bulenox Option 1 &#36;50K \* | 44% | 34% | target 6%; maximum loss 5%, trailing after every trade; at most 21 trading days | [24 Dec 2026](https://bulenox.com/help-center/qualification) |
| Lucid Trading LucidPro &#36;50K † | 41% | 47% | target 6%; maximum loss 4%, trailing at the end of the day up to 0.2% above the start | [24 Dec 2026](https://support.lucidtrading.com/en/articles/12890029-lucidpro-evaluation-account) |
| Tradeify Growth Gauntlet &#36;25K or &#36;50K † | 40% | 45% | target 6%; maximum loss 4%, trailing at the end of the day | [24 Dec 2026](https://help.tradeify.co/en/articles/19080820-growth-gauntlet-faq) |
| Topstep &#36;50K † | 37% | 47% | target 6%; maximum loss 4%, trailing at the end of the day up to the start; best day at most 55% of the profit; at least 2 trading days | [24 Dec 2026](https://help.topstep.com/en/articles/8284197-trading-combine-parameters) |
| Tradeify Growth Gauntlet &#36;100K † | 37% | 39% | target 6%; maximum loss 3.5%, trailing at the end of the day | [24 Dec 2026](https://help.tradeify.co/en/articles/19080820-growth-gauntlet-faq) |
| Apex &#36;50K Intraday \* | 35% | 32% | target 6%; maximum loss 4%, trailing after every trade; at most 21 trading days | [24 Dec 2026](https://apextraderfunding.com/help-center/evaluation-accounts-ea/intraday-trailing-drawdown-evaluations/) |
| City Traders Imperium 1-Step | 35% | 44% | target 8%; maximum loss 5%, trailing after every trade; at least 3 profitable days | [24 Dec 2026](https://citytradersimperium.com/helpcenter/articles/12878004-1-step-challenge/) |
| Lucid Trading LucidPro &#36;100K or &#36;150K † | 34% | 38% | target 6%; maximum loss 3%, trailing at the end of the day up to 0.1% above the start | [24 Dec 2026](https://support.lucidtrading.com/en/articles/12890029-lucidpro-evaluation-account) |
| Lucid Trading LucidFlex &#36;50K † | 32% | 47% | target 6%; maximum loss 4%, trailing at the end of the day up to 0.2% above the start; best day at most 40% of the profit | [24 Dec 2026](https://support.lucidtrading.com/en/articles/12945790-lucidflex-evaluation-account) |
| Earn2Trade Access &#36;25K or &#36;50K | 32% | 46% | target 6%; maximum loss 4%, trailing at the end of the day up to the start; best day at most 40% of the profit; at most 42 trading days | [24 Dec 2026](https://www.earn2trade.com/access) |
| Topstep &#36;100K or &#36;150K † | 31% | 38% | target 6%; maximum loss 3%, trailing at the end of the day up to the start; best day at most 55% of the profit; at least 2 trading days | [24 Dec 2026](https://help.topstep.com/en/articles/8284197-trading-combine-parameters) |
| Bulenox Option 2 &#36;100K or &#36;150K † | 30% | 28% | target 6%; maximum loss 3%, trailing at the end of the day; at most 21 trading days | [24 Dec 2026](https://bulenox.com/help-center/qualification) |
| Mubite One-Step Lite | 28% | 62% | target 8%; maximum loss 4%; daily loss limit 3% of the day's opening balance; one trade that loses 3% ends it; at least 5 profitable days | [24 Dec 2026](https://mubite.com/en/challengeRules) |
| Lucid Trading LucidFlex &#36;100K or &#36;150K † | 27% | 38% | target 6%; maximum loss 3%, trailing at the end of the day up to 0.1% above the start; best day at most 40% of the profit | [24 Dec 2026](https://support.lucidtrading.com/en/articles/12945790-lucidflex-evaluation-account) |
| Earn2Trade Access &#36;100K or &#36;150K | 27% | 37% | target 6%; maximum loss 3%, trailing at the end of the day up to the start; best day at most 40% of the profit; at most 42 trading days | [24 Dec 2026](https://www.earn2trade.com/access) |
| Tradeify Select &#36;25K or &#36;50K | 25% | 45% | target 6%; maximum loss 4%, trailing at the end of the day; best day at most 40% of the profit | [24 Dec 2026](https://help.tradeify.co/en/articles/12853921-select-evaluation-accounts) |
| Mubite One-Step Pro | 24% | 73% | target 10%; maximum loss 6%; daily loss limit 3% of the day's opening balance; one trade that loses 3% ends it; at least 3 profitable days | [24 Dec 2026](https://mubite.com/en/challengeRules) |
| The5ers Pro Growth | 24% | 73% | target 10%; maximum loss 6%; daily loss limit 3% of the day's opening balance; at least 3 profitable days | [24 Dec 2026](https://the5ers.com/faqs/what-is-the-drawdown-rule-for-progrowth/) |
| Bulenox Option 1 &#36;100K or &#36;150K \* | 24% | 26% | target 6%; maximum loss 3%, trailing after every trade; at most 21 trading days | [24 Dec 2026](https://bulenox.com/help-center/qualification) |
| FundingPips 1 Step Flex, 3% daily limit | 22% | 91% | target 12%; maximum loss 12%; daily loss limit 3% of the day's opening balance | [24 Dec 2026](https://fundingpips.com/trading-objectives) |
| The5ers Bootcamp | 21% | 36% | target 6%, then 6%, then 6%; maximum loss 5% | [24 Dec 2026](https://the5ers.com/bootcamp/) |
| FTMO 1-Step | 17% | 76% | target 10%; maximum loss 10%, trailing at the end of the day; daily loss limit 3%; best day at most 50% of the profit | [24 Dec 2026](https://ftmo.com/en/trading-objectives/#1-step) |
| Tradeify Select &#36;100K or &#36;150K | 17% | 32% | target 6%; maximum loss 3%, trailing at the end of the day; best day at most 40% of the profit | [24 Dec 2026](https://help.tradeify.co/en/articles/12853921-select-evaluation-accounts) |
| Earn2Trade Gauntlet Mini &#36;50K | 16% | 40% | target 6%; maximum loss 4%, trailing at the end of the day up to the start; daily loss limit 2.2%; best day at most 30% of the profit; at most 42 trading days | [24 Dec 2026](https://help.earn2trade.com/en/articles/5941958-what-are-the-evaluation-rules) |
| Earn2Trade Gauntlet Mini &#36;100K | 16% | 37% | target 6%; maximum loss 3.5%, trailing at the end of the day up to the start; daily loss limit 2.2%; best day at most 30% of the profit; at most 42 trading days | [24 Dec 2026](https://help.earn2trade.com/en/articles/5941958-what-are-the-evaluation-rules) |
| Earn2Trade Gauntlet Mini &#36;150K | 16% | 33% | target 6%; maximum loss 3%, trailing at the end of the day up to the start; daily loss limit 2.2%; best day at most 30% of the profit; at most 42 trading days | [24 Dec 2026](https://help.earn2trade.com/en/articles/5941958-what-are-the-evaluation-rules) |
| Earn2Trade Trader Career Path &#36;25K | 15% | 49% | target 7%; maximum loss 6%, trailing at the end of the day up to the start; daily loss limit 2.2%; best day at most 30% of the profit; at most 42 trading days | [24 Dec 2026](https://help.earn2trade.com/en/articles/5941958-what-are-the-evaluation-rules) |
| FundingPips 2 Step Pro | 12% | 59% | target 6%, then 6%; maximum loss 6%; daily loss limit 3% of the day's opening balance | [24 Dec 2026](https://fundingpips.com/trading-objectives) |
| FundingPips 2 Step Standard, 3% daily limit | 11% | 80% | target 8%, then 5%; maximum loss 10%; daily loss limit 3% of the day's opening balance | [24 Dec 2026](https://fundingpips.com/trading-objectives) |
| FundingPips 1 Step Labs 001 | 10% | 8% | target 5%; maximum loss 3%, trailing at the end of the day up to the start; daily loss limit 1% of the day's opening balance | [24 Dec 2026](https://fundingpips.com/trading-objectives) |
| FundingPips 1 Step Flex, 2% daily limit | 8% | 91% | target 12%; maximum loss 12%; daily loss limit 2% of the day's opening balance | [24 Dec 2026](https://fundingpips.com/trading-objectives) |
<!-- table:end -->

\* Open profit raises this limit too, so the real odds are lower.<br>
† There is also a daily limit, but it only stops trading until the next day. It is not counted here. At Topstep and Lucid Trading it is optional.

Apex's page does not open in our country, so we read it through a search engine.

This is not a list of the best firms: prices, payouts and the firms themselves are not in the numbers. Other pages of fibalgo.com have an affiliate link to FundedNext. There are no affiliate links here.

## Traders and a coin flip

We found six prop firms that publish how many of their challenges are passed and whose rules of that time we could still find. We played a coin under those rules. As of 24 December 2026:

| Firm and period | Passed, by the firm's own count | Coin flip, same rules |
|---|---:|---:|
| Topstep, 2025 | [16.8%](https://www.topstep.com/topstep-prop) | 17–21% |
| Tradeify, August 2025 to July 2026 | [17.2%](https://tradeify.co/select-plan) | 11–21% |
| Take Profit Trader, 2025 | [36.2%](https://takeprofittrader.com/) | 17–29% |
| Earn2Trade, 2025 | [8.9%](https://www.earn2trade.com/non-us) | 11–14% at 0.5% risk |
| Hypernova Tight, last 90 days | [19.6%](https://hypernova.xyz/stats) | 11% |
| Hypernova Low, last 90 days | [22.1%](https://hypernova.xyz/stats) | 10% |
| Hypernova Medium, last 90 days | [30.6%](https://hypernova.xyz/stats) | 23% |
| Propr 1-Step, since February 2026 | [17.4%](https://www.propr.xyz/transparency) | 7–11% |
| Propr 2-Step, since February 2026 | [15.7%](https://www.propr.xyz/transparency) | 7% |

The coin has a range where a firm's account sizes or plans have different rules.

- **The overlap doesn't mean that traders are guessing.** The rules set a ceiling for anyone without an edge. With a 9% target and a 3% loss limit, as in Hypernova Tight, it is about one challenge in four, whatever the risk per trade, and that is before costs.
- **The firms count differently.** Topstep, Tradeify and Earn2Trade divide by the challenges started (Earn2Trade by new subscriptions), so an abandoned one counts as not passed. Hypernova and Propr divide by the finished ones. Take Profit Trader only says “all Trading Tests”.
- **The coin depends on our assumptions:** 50% wins, a win as large as a loss, 3 trades a day, 1% risk, costs of 5% of the risk, closed trades only. With costs of 10%, it passes 2% to 19%. In a separate calculation that counts open losses too, it passes 7% to 27%.
- **Earn2Trade's row is at 0.5% risk,** because its daily limit is 2.2%. At 1%, two losses with costs already take 2.1%, so even a small open loss on the third trade ends the challenge. Counting open losses, the coin passes 3–4% at 1% risk and 10–14% at 0.5%.
- **Where the rules come from:** [`pass_rates.json`](pass_rates.json) has the rules of each period and their sources, mostly archived help pages of the firms. Earn2Trade's site isn't archived, so its 2025 rules come from a table by TradingFinder. [TradingLookup's table](https://huggingface.co/datasets/TradingLookup/prop-firms-pass-and-payout-rates) (CC BY 4.0) and [The Prop Journalist's list](https://thepropjournalist.com/analysis/prop-firm-pass-rates/) helped us find the firms. We don't recommend any of them.

```text
python prop_firm_simulator.py --rules pass_rates.json --win 50 --rr 1 --risk 1 0.5 --details
```

<!-- coin:start -->
The same coin passes both steps of today's FTMO 2-Step about once in eight tries. Without trading costs, it would be once in three: step 1 needs a 10% profit and lasts about 100 trades on average, so costs alone take 5% of the account.
<!-- coin:end -->

## When a firm changes a rule

<!-- change:start -->
Since November 2026, eleven firms have changed the rules of 17 challenges: ten got stricter, seven got looser. For our example trader, the odds on FTMO's 2-Step Swing in some countries go from 59% to 6% at 1% risk per trade and stay at 79% at 0.5%.
<!-- change:end -->

**[Did prop firm challenges get harder?](rule-changes.md)** shows every change before and after, with the firms' own pages. The old and the new rules are in [`rule_changes.json`](rule_changes.json).

### Stop after two losses

How often the trader above passes FTMO's 2-Step Swing with the new rules, taking all three trades of a day or stopping after two losses in a row:

<!-- stop:start -->
| Risk per trade | All three trades | Stop after two losses |
|---:|---:|---:|
| 0.9% | 61% | 61% |
| 1% | 6% | 58% |
| 1.25% | 10% | 52% |
| 1.5% | 5% | 5% |
<!-- stop:end -->

With fees, three losses cost 2.84% at 0.9% risk, still inside the 3% daily limit, and 3.15% at 1%. At 1.5% risk, two losses are already too many.

```text
python prop_firm_simulator.py "swing, now" --rules rule_changes.json --risk 0.9 1 1.25 1.5 --stop-after 2
```

## What is counted, and what is not

- **The odds follow from the numbers you type.** They are not a promise. Your win rate is an estimate, and real wins and losses can come in streaks. Here every trade is a draw of its own, always with the same risk.
- **Only closed trades are played.** Firms also count open losses, so the real odds are lower, most of all for trades that go far against you before they win. Earn2Trade's 2.2% daily limit shows it best: at 1% risk, two losses already take 2.1%, so a third trade ends the challenge as soon as it goes slightly against you. With open losses, the 1% odds in those four rows are about half as high.
- **Deadlines:** 30 calendar days are 21 trading days here, 60 are 42. Without a deadline, an attempt is given up after 500 trading days.
- **Minimum trading days** make a challenge longer, they never fail it. Profitable days are counted like trading days.

## Add a challenge

Write it into a file of your own and name the file with `--rules`. All numbers are percent of the starting balance.

```json
[{"name": "My firm", "targets": [8, 5], "max_loss": 8, "trailing": "day", "stops_at": 0, "daily_loss": 4, "best_day": 40}]
```

| Field | What it means |
|---|---|
| `targets` | Profit target of each phase, one to four |
| `max_loss` | The loss that ends the challenge |
| `trailing` | `"day"`: the limit follows the highest balance at the end of a day. `"trade"`: it follows the highest balance after a trade. Leave it out if the limit stays where it is |
| `stops_at` | A trailing limit stops here: `0` is the starting balance, `0.2` is 0.2% above it |
| `daily_loss` | The loss of one day that ends the challenge. Add `"daily_from": "opening"` if it is a percentage of the balance at the start of the day |
| `daily_pause` | `true`: at `daily_loss`, trading only stops until the next day. The trade that reaches the limit counts with its full loss. `"once"`: the second time ends the challenge. Without `daily_loss`, `true` only adds the footnote † to the table above |
| `daily_profit` | At most this much profit of one day counts toward the target |
| `trade_loss` | The loss of one trade that ends it, in percent of the balance before the trade |
| `best_day` | The best day may be at most this percentage of the whole profit. Add `"best_day_of": "winning_days"` if it is a percentage of the profit of all winning days, without the losing days |
| `min_days`, `profitable_days`, `max_days` | Trading days per phase |
| `open_profit` | `true` adds the footnote * to the table above, the odds stay the same |

**Is a rule here out of date?** Please [open an issue](https://github.com/FibAlgo/prop-firm-simulator/issues/new) with a link to the firm's page. Firms change their rules often, so read that page yourself before you pay.

## Can you trust the numbers?

- Without costs, a coin should reach a 10% target before a 10% loss half of the time, and a 5% target two times out of three. The script does.
- The random numbers are fixed, so the same entries always give the same result. We picked a set in which the coin comes out right. With another set (`SEED` in the script), the odds can be about one point higher or lower.
- The same rules run on [our web page](https://fibalgo.com/tools/prop-firm-simulator?utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme), written in another language. Both use the same random numbers. On 24 December 2026, all 44 challenges had exactly the same number of passes on both.
- `python -m unittest` runs the tests. GitHub runs them after every change and writes the tables above again.

[MIT license](LICENSE). The firms have no part in this project, and their names belong to them. For education, not investment advice.

[35 free TradingView indicators](https://fibalgo.com/library?utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme) (order blocks, fair value gaps, liquidity, Wyckoff) open with a [free FibAlgo account](https://fibalgo.com/signup?plan=basic&utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme-signup).
