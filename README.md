# Prop firm simulator

**English** · [简体中文](README.zh-CN.md)

Type your win rate and your risk per trade, and see how often you would pass 44 prop firm challenges: FTMO, Topstep, Apex, The5ers, FundingPips and seven more firms. One Python file, nothing to install. No Python? [Try one challenge at a time in your browser](https://fibalgo.com/tools/prop-firm-simulator?utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme-top).

<!-- short:start -->
- **At the six prop firms we could check, 9% to 36% of challenges are passed, depending on the firm. A simulated coin flip under the same rules passes 7% to 29%.** The first range comes from the firms' own pages. The overlap doesn't mean that traders are guessing. [Firm by firm](#traders-and-a-coin-flip) · [What if a whole contest flipped a coin?](#what-if-everyone-flipped-a-coin)
- **A trader who makes money on average (45% wins, each win 1.5 times a loss, 3 trades a day) passes FundingPips' 1 Step Flex 8% of the time at 1% risk per trade, and 91% at 0.5%.** At 1% risk, two losses at the start of a day, with costs, already break its 2% daily limit. At 0.5%, even three losses in a day stay within it. [Contest or challenge? The best risk is not the same](#contest-or-challenge)
- **Bulenox sells the same &#36;50K challenge with two kinds of drawdown: same list price, same target, same &#36;2,500 limit. At 1% risk per trade, that trader passes 35% of the time if open profit moves the limit, and 44% if it only moves at the end of the day.** Open losses count in both. [Intraday or end-of-day?](#intraday-or-end-of-day-drawdown)
- **On FTMO's 1-Step, a stop for the day after two losses takes that trader's odds of passing from 17% to 61% at 1% risk per trade.** With costs, three losses in one day take 3.15% and break the 3% daily limit. At 0.9% risk, they fit under it, and the stop makes no difference. [When the stop helps, and when it does not](#stop-after-two-losses) · [All 19 rule changes](rule-changes.md)

Apart from the firms' own pass rates, all odds here are simulated: 10,000 attempts each, 3 trades a day, costs of 5% of the risk. Only closed trades count, except where it says that open losses do. The trader is made up. The coin wins half of its trades, a win is as large as a loss, and it risks 1% (0.5% at Earn2Trade).
<!-- short:end -->

<!-- picture:start -->
<img src='odds.svg' width='860' alt='The same trader at 1% and at 0.5% risk per trade in 13 prop firm challenges'>

**Smaller is not always better.** Bulenox’s Option 2 (&#36;50K) ends after 30 days. At 0.5% risk, this trader often runs out of time and passes in 34% of the attempts. At 1% risk, it is 48%.

For Apex, the picture counts open profit and open losses, because open profit raises its limit.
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
| `--open-losses` | Also count the open loss of every trade, in all challenges | only in those marked \* |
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
| Lucid Trading LucidPro &#36;50K † | 41% | 47% | target 6%; maximum loss 4%, trailing at the end of the day up to 0.2% above the start | [24 Dec 2026](https://support.lucidtrading.com/en/articles/12890029-lucidpro-evaluation-account) |
| Tradeify Growth Gauntlet &#36;25K or &#36;50K † | 40% | 45% | target 6%; maximum loss 4%, trailing at the end of the day | [24 Dec 2026](https://help.tradeify.co/en/articles/19080820-growth-gauntlet-faq) |
| Topstep &#36;50K † | 37% | 47% | target 6%; maximum loss 4%, trailing at the end of the day up to the start; best day at most 55% of the profit; at least 2 trading days | [24 Dec 2026](https://help.topstep.com/en/articles/8284197-trading-combine-parameters) |
| Tradeify Growth Gauntlet &#36;100K † | 37% | 39% | target 6%; maximum loss 3.5%, trailing at the end of the day | [24 Dec 2026](https://help.tradeify.co/en/articles/19080820-growth-gauntlet-faq) |
| Bulenox Option 1 &#36;50K \* | 35% | 33% | target 6%; maximum loss 5%, trailing with open profit too; at most 21 trading days | [24 Dec 2026](https://bulenox.com/help-center/qualification) |
| City Traders Imperium 1-Step | 35% | 44% | target 8%; maximum loss 5%, trailing after every trade; at least 3 profitable days | [24 Dec 2026](https://citytradersimperium.com/helpcenter/articles/12878004-1-step-challenge/) |
| Lucid Trading LucidPro &#36;100K or &#36;150K † | 34% | 38% | target 6%; maximum loss 3%, trailing at the end of the day up to 0.1% above the start | [24 Dec 2026](https://support.lucidtrading.com/en/articles/12890029-lucidpro-evaluation-account) |
| Lucid Trading LucidFlex &#36;50K † | 32% | 47% | target 6%; maximum loss 4%, trailing at the end of the day up to 0.2% above the start; best day at most 40% of the profit | [24 Dec 2026](https://support.lucidtrading.com/en/articles/12945790-lucidflex-evaluation-account) |
| Earn2Trade Access &#36;25K or &#36;50K | 32% | 46% | target 6%; maximum loss 4%, trailing at the end of the day up to the start; best day at most 40% of the profit; at most 42 trading days | [24 Dec 2026](https://www.earn2trade.com/access) |
| Topstep &#36;100K or &#36;150K † | 31% | 38% | target 6%; maximum loss 3%, trailing at the end of the day up to the start; best day at most 55% of the profit; at least 2 trading days | [24 Dec 2026](https://help.topstep.com/en/articles/8284197-trading-combine-parameters) |
| Bulenox Option 2 &#36;100K or &#36;150K † | 30% | 28% | target 6%; maximum loss 3%, trailing at the end of the day; at most 21 trading days | [24 Dec 2026](https://bulenox.com/help-center/qualification) |
| Mubite One-Step Lite | 28% | 62% | target 8%; maximum loss 4%; daily loss limit 3% of the day's opening balance; one trade that loses 3% ends it; at least 5 profitable days | [24 Dec 2026](https://mubite.com/en/challengeRules) |
| Lucid Trading LucidFlex &#36;100K or &#36;150K † | 27% | 38% | target 6%; maximum loss 3%, trailing at the end of the day up to 0.1% above the start; best day at most 40% of the profit | [24 Dec 2026](https://support.lucidtrading.com/en/articles/12945790-lucidflex-evaluation-account) |
| Earn2Trade Access &#36;100K or &#36;150K | 27% | 37% | target 6%; maximum loss 3%, trailing at the end of the day up to the start; best day at most 40% of the profit; at most 42 trading days | [24 Dec 2026](https://www.earn2trade.com/access) |
| Apex &#36;50K Intraday \* | 25% | 29% | target 6%; maximum loss 4%, trailing with open profit too; at most 21 trading days | [24 Dec 2026](https://apextraderfunding.com/help-center/evaluation-accounts-ea/intraday-trailing-drawdown-evaluations/) |
| Tradeify Select &#36;25K or &#36;50K | 25% | 45% | target 6%; maximum loss 4%, trailing at the end of the day; best day at most 40% of the profit | [24 Dec 2026](https://help.tradeify.co/en/articles/12853921-select-evaluation-accounts) |
| Mubite One-Step Pro | 24% | 73% | target 10%; maximum loss 6%; daily loss limit 3% of the day's opening balance; one trade that loses 3% ends it; at least 3 profitable days | [24 Dec 2026](https://mubite.com/en/challengeRules) |
| The5ers Pro Growth | 24% | 73% | target 10%; maximum loss 6%; daily loss limit 3% of the day's opening balance; at least 3 profitable days | [24 Dec 2026](https://the5ers.com/faqs/what-is-the-drawdown-rule-for-progrowth/) |
| FundingPips 1 Step Flex, 3% daily limit | 22% | 91% | target 12%; maximum loss 12%; daily loss limit 3% of the day's opening balance | [24 Dec 2026](https://fundingpips.com/trading-objectives) |
| The5ers Bootcamp | 21% | 36% | target 6%, then 6%, then 6%; maximum loss 5% | [24 Dec 2026](https://the5ers.com/bootcamp/) |
| FTMO 1-Step | 17% | 76% | target 10%; maximum loss 10%, trailing at the end of the day; daily loss limit 3%; best day at most 50% of the profit | [24 Dec 2026](https://ftmo.com/en/trading-objectives/#1-step) |
| Tradeify Select &#36;100K or &#36;150K | 17% | 32% | target 6%; maximum loss 3%, trailing at the end of the day; best day at most 40% of the profit | [24 Dec 2026](https://help.tradeify.co/en/articles/12853921-select-evaluation-accounts) |
| Earn2Trade Gauntlet Mini &#36;50K | 16% | 40% | target 6%; maximum loss 4%, trailing at the end of the day up to the start; daily loss limit 2.2%; best day at most 30% of the profit; at most 42 trading days | [24 Dec 2026](https://help.earn2trade.com/en/articles/5941958-what-are-the-evaluation-rules) |
| Earn2Trade Gauntlet Mini &#36;100K | 16% | 37% | target 6%; maximum loss 3.5%, trailing at the end of the day up to the start; daily loss limit 2.2%; best day at most 30% of the profit; at most 42 trading days | [24 Dec 2026](https://help.earn2trade.com/en/articles/5941958-what-are-the-evaluation-rules) |
| Earn2Trade Gauntlet Mini &#36;150K | 16% | 33% | target 6%; maximum loss 3%, trailing at the end of the day up to the start; daily loss limit 2.2%; best day at most 30% of the profit; at most 42 trading days | [24 Dec 2026](https://help.earn2trade.com/en/articles/5941958-what-are-the-evaluation-rules) |
| Bulenox Option 1 &#36;100K or &#36;150K \* | 15% | 20% | target 6%; maximum loss 3%, trailing with open profit too; at most 21 trading days | [24 Dec 2026](https://bulenox.com/help-center/qualification) |
| Earn2Trade Trader Career Path &#36;25K | 15% | 49% | target 7%; maximum loss 6%, trailing at the end of the day up to the start; daily loss limit 2.2%; best day at most 30% of the profit; at most 42 trading days | [24 Dec 2026](https://help.earn2trade.com/en/articles/5941958-what-are-the-evaluation-rules) |
| FundingPips 2 Step Pro | 12% | 59% | target 6%, then 6%; maximum loss 6%; daily loss limit 3% of the day's opening balance | [24 Dec 2026](https://fundingpips.com/trading-objectives) |
| FundingPips 2 Step Standard, 3% daily limit | 11% | 80% | target 8%, then 5%; maximum loss 10%; daily loss limit 3% of the day's opening balance | [24 Dec 2026](https://fundingpips.com/trading-objectives) |
| FundingPips 1 Step Labs 001 | 10% | 8% | target 5%; maximum loss 3%, trailing at the end of the day up to the start; daily loss limit 1% of the day's opening balance | [24 Dec 2026](https://fundingpips.com/trading-objectives) |
| FundingPips 1 Step Flex, 2% daily limit | 8% | 91% | target 12%; maximum loss 12%; daily loss limit 2% of the day's opening balance | [24 Dec 2026](https://fundingpips.com/trading-objectives) |
<!-- table:end -->

\* Open profit raises this limit, so open profit and open losses are counted here. In the other rows, only closed trades are.<br>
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
- **The coin depends on our assumptions:** 50% wins, a win as large as a loss, 3 trades a day, 1% risk, costs of 5% of the risk, closed trades only. With costs of 10%, it passes 2% to 19%. With `--open-losses`, it passes 6% to 27%.
- **Earn2Trade's row is at 0.5% risk,** because its daily limit is 2.2%. At 1%, two losses with costs already take 2.1%, so even a small open loss on the third trade ends the challenge. Counting open losses, the coin passes 3–4% at 1% risk and 10–14% at 0.5%.
- **Where the rules come from:** [`pass_rates.json`](pass_rates.json) has the rules of each period and their sources, mostly archived help pages of the firms. Earn2Trade's site isn't archived, so its 2025 rules come from a table by TradingFinder. [TradingLookup's table](https://huggingface.co/datasets/TradingLookup/prop-firms-pass-and-payout-rates) (CC BY 4.0) and [The Prop Journalist's list](https://thepropjournalist.com/analysis/prop-firm-pass-rates/) helped us find the firms. We don't recommend any of them.

```text
python prop_firm_simulator.py --rules pass_rates.json --win 50 --rr 1 --risk 1 0.5 --details
```

<!-- coin:start -->
The same coin passes both steps of today's FTMO 2-Step about once in eight tries. Without trading costs, it would be once in three: step 1 needs a 10% profit and lasts about 100 trades on average, so costs alone take 5% of the account.
<!-- coin:end -->

## Intraday or end-of-day drawdown?

Bulenox sells its Qualification accounts with [two kinds of trailing drawdown](https://bulenox.com/accounts-pricing). The list price, the target and the size of the limit are the same, and you can't switch later. In Option 1, the limit follows your highest account value in real time, open profit included. In Option 2, it only moves at the end of the day. This is how often two made-up traders pass the &#36;50K challenge:

<!-- drawdown:start -->
| Trader | Risk per trade | Option 1: open profit moves the limit | Option 2: it moves at the end of the day |
|---|---:|---:|---:|
| 45% wins, each win 1.5 times a loss | 1% | 35% | 44% |
| 45% wins, each win 1.5 times a loss | 0.5% | 33% | 34% |
| 40% wins, each win 2 times a loss | 1% | 39% | 52% |
| 40% wins, each win 2 times a loss | 0.5% | 50% | 53% |

Open losses count in both columns. The table of all challenges shows 48% for Option 2, because it leaves them out there.
<!-- drawdown:end -->

- **Why is Option 1 harder?** A trade that is up first and then hits its stop loses the same in both. But if its open profit was a new high for the account, Option 1 has raised the limit as well, and less room is left.
- **Why does the gap almost close at 0.5% risk?** It takes twice as many losses to reach the limit, and the challenge ends after 30 days. Many attempts run out of time before they get there.
- **Is end-of-day always easier?** No. Some firms add a daily loss limit to it that can end the challenge. At 1% risk, that can be harder than an intraday limit.
- **What is not counted?** Option 2 also has a daily limit of 2.2% that stops trading until the next day. It would change these odds by less than one point. And Option 2 allows more contracts only as the account grows.

This is a simulation, not advice on which one to buy.

```text
python prop_firm_simulator.py bulenox --open-losses
python prop_firm_simulator.py bulenox --open-losses --win 40 --rr 2
```

## Contest or challenge?

Some prop firms hold free trading contests with loss limits like those of a challenge. [FundedNext's](https://fundednext.com/competition), for example, is over for you if you lose more than 5% in a day, open losses included, or more than 10% in total. A contest asks for a large profit by a fixed day, a challenge for a smaller one, often without a deadline. That changes what more risk does to your odds. We played both 10,000 times with the same made-up trader: 45% wins, each win 1.5 times a loss, 3 trades a day, costs of 5% of the risk. This is how often they reach +20% in a contest with these limits, and how often they pass a 2-Step challenge with the same ones:

<!-- contest:start -->
| Risk per trade | Two-week contest: +20% | One-month contest: +20% | 2-Step challenge: +8%, then +5% |
|---:|---:|---:|---:|
| 0.75% | <1% | 3% | 67% |
| 1% | <1% | 11% | 59% |
| 1.5% | 9% | 29% | 50% |
| 2% | 10% | 11% | 19% |
| 3% | 12% | 12% | 18% |

Open losses count in all three columns. A month is 22 trading days here, two weeks are 10.

- **In the one-month contest, 29% of the attempts reach +20% at 1.5% risk, but only 11% at 2%.** With costs, three losses in one day take 4.7% at 1.5% risk and fit under the 5% daily limit. At 2%, they take 6.3% and end the contest. The drop comes at about 1.6% risk. In the two-week contest, there is none: 9% and 10%.
- **In this challenge, less risk is better.** It has no deadline, so the less this trader risks, the more often they pass. In the one-month contest, 71% of the attempts at 1% risk run out of time.
- **With two trades a day, the drop comes at about 2.4%.** At 2.3% risk, 35% of the attempts then reach +20% within a month, at 2.5% only 8%.
- **Without a daily limit, there is no such drop.** Within a month, 40% of the attempts reach +20% at 2% risk, and 41% at 3%.
- **20% is only an example.** Nobody knows before the end what it takes to win. For another target, other limits or another length, change [`contest.json`](contest.json).
<!-- contest:end -->

This is a simulation, not advice on how much to risk.

```text
python prop_firm_simulator.py --rules contest.json --risk 0.75 1 1.5 2 3
python prop_firm_simulator.py "contest, a month" --rules contest.json --trades 2 --risk 2.3 2.5
```

### What if everyone flipped a coin?

**438 traders entered a free prop firm competition in October, and +0.5% was enough for tenth place. If all 438 had flipped a coin for every trade instead, tenth place would have taken about +13%.**

The firm holds one every month on demo accounts and publishes the top ten. A loss of 4% in a day or 10% in total ends an account. Our coin wins half of its trades, a win is as large as a loss, and it takes 3 trades a day at 1% risk each, with costs of 5% of the risk. Open losses count. We played it under the same rules in all six contests from June to November 2026:

| 2026 | Entered | Real tenth place | Tenth place if everyone flipped a coin |
|---|---:|---:|---:|
| June | 414 | +21.0% | +12.7% |
| July | 351 | +9.1% | +11.6% |
| August | 476 | +1.8% | +13.8% |
| September | 392 | +1.9% | +12.7% |
| October | 438 | +0.5% | +12.7% |
| November | 551 | +5.6% | +13.8% |

The last column is the middle outcome. In October, tenth place is between +10.7% and +14.7% in 9 of 10 such contests.

- **This doesn't mean that traders are worse than a coin.** Everyone who entered is counted, and some may never have placed a trade. One coin in three does better than October's tenth place, so about 30 coins would have been enough to match it.
- **The winners were out of the coin's reach.** First place ended between +44% and +121%. With these settings, a coin gets that far in fewer than 1 of 1,000 contests. So the table doesn't show that the winners were lucky.
- **The risk matters.** At 2% risk per trade, two losses with costs take 4.2% and break the daily limit. Then 99 of 100 coins are out before the month ends.

We leave out the firm's name, because this is about contests, not about one firm. If you want to check the results, write to partners@fibalgo.com and we'll send you the links.

`coin_contest.py` counts every possible number of wins and losses with its exact chance. Try another risk, your own win rate, or a contest of your own:

```text
python coin_contest.py
python coin_contest.py --risk 2
python coin_contest.py --win 45 --rr 1.5
python coin_contest.py --entered 1000 --days 10 --daily-loss 5
```

## When a firm changes a rule

<!-- change:start -->
Since November 2026, twelve firms have changed the rules of 19 challenges: twelve got stricter, seven got looser.

**FTMO's new 2-Step Swing rules are only for clients in Thailand and the Philippines, FTMO told us on 24 December 2026.** Its own page says “selected countries”. The daily limit there is 3% instead of 5%. For a trader who wins 45% of the trades and makes 1.5 times the risk with each win, the odds of passing go from 59% to 6% at 1% risk per trade and from 62% to 61% at 0.9%. At 0.5%, they stay at 79%. [More about FTMO's Swing rules](rule-changes.md#which-countries-have-ftmos-new-swing-rules)
<!-- change:end -->

**[Did prop firm challenges get harder?](rule-changes.md)** shows every change before and after, with the firms' own pages. The old and the new rules are in [`rule_changes.json`](rule_changes.json).

## Stop after two losses

How often our example trader (45% wins, each win 1.5 times a loss, 3 trades a day) passes FTMO's 1-Step, taking all three trades of a day or stopping after two losses in a row:

<!-- stop:start -->
| Risk per trade | All three trades | Stop after two losses |
|---:|---:|---:|
| 0.9% | 63% | 63% |
| 1% | 17% | 61% |
| 1.25% | 21% | 56% |
| 1.5% | 12% | 12% |
<!-- stop:end -->

With fees, three losses cost 2.84% at 0.9% risk, still inside the 3% daily limit, and 3.15% at 1%. At 1.5% risk, two losses are already too many.

```text
python prop_firm_simulator.py "ftmo 1" --risk 0.9 1 1.25 1.5 --stop-after 2
```

## What is counted, and what is not

- **The odds follow from the numbers you type.** They are not a promise. Your win rate is an estimate, and real wins and losses can come in streaks. Here every trade is a draw of its own, always with the same risk.
- **Only closed trades are played, except in the three challenges marked \*.** Firms also count open losses, so the real odds are lower. `--open-losses` counts them everywhere: at 1% risk, most of the odds above then drop by 1 to 4 points. The four rows of Earn2Trade with a 2.2% daily limit drop to about half: two losses already take 2.1%, so a third trade ends the challenge as soon as it goes slightly against you.
- **When open losses count, each trade is a random walk** from the entry to the stop or to the target, whichever comes first. Real prices don't always move like that, so take the difference as an estimate.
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
| `trailing` | `"day"`: the limit follows the highest balance at the end of a day. `"trade"`: it follows the highest balance after a trade. `"open"`: it follows the highest account value, open profit included, and open losses count too. Leave it out if the limit stays where it is |
| `stops_at` | A trailing limit stops here: `0` is the starting balance, `0.2` is 0.2% above it |
| `daily_loss` | The loss of one day that ends the challenge. Add `"daily_from": "opening"` if it is a percentage of the balance at the start of the day |
| `daily_pause` | `true`: at `daily_loss`, trading only stops until the next day. The trade that reaches the limit counts with its full loss. `"once"`: the second time ends the challenge. Without `daily_loss`, `true` only adds the footnote † to the table above |
| `daily_profit` | At most this much profit of one day counts toward the target |
| `trade_loss` | The loss of one trade that ends it, in percent of the balance before the trade |
| `best_day` | The best day may be at most this percentage of the whole profit. Add `"best_day_of": "winning_days"` if it is a percentage of the profit of all winning days, without the losing days |
| `min_days`, `profitable_days`, `max_days` | Trading days per phase |
| `open_losses` | `true` also counts open losses, like `--open-losses` |

**Is a rule here out of date?** Please [open an issue](https://github.com/FibAlgo/prop-firm-simulator/issues/new) with a link to the firm's page. Firms change their rules often, so read that page yourself before you pay.

## Can you trust the numbers?

- Without costs, a coin should reach a 10% target before a 10% loss half of the time, and a 5% target two times out of three. The script does.
- A limit that follows open profit has an exact answer too: without costs, a coin should make 6% before it falls 5% below its highest point in 30% of the attempts. The script does.
- **Another simulation agrees.** [TradingLookup](https://tradinglookup.com/prop-firms/pass-probability-study/) (CC BY 4.0) publishes simulated pass rates of four traders in 148 challenges. We played the same traders with the rules in their file, closed trades only: 565 of the 592 pass rates came out within 2 points of theirs, or 545 if we don't guess how their study lowers the risk in tight challenges. This checks the arithmetic, not the rules.
- The random numbers are fixed, so the same entries always give the same result. We picked a set in which the coin comes out right. With another set (`SEED` in the script), the odds can be about one point higher or lower.
- The same rules run on [our web page](https://fibalgo.com/tools/prop-firm-simulator?utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme), written in another language. Both use the same random numbers. On 24 December 2026, all 44 challenges had exactly the same number of passes on both.
- `python -m unittest` runs the tests. GitHub runs them after every change and writes the tables above again.

[MIT license](LICENSE). The firms have no part in this project, and their names belong to them. For education, not investment advice.

[35 free TradingView indicators](https://fibalgo.com/library?utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme) (order blocks, fair value gaps, liquidity, Wyckoff) open with a [free FibAlgo account](https://fibalgo.com/signup?plan=basic&utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme-signup).
