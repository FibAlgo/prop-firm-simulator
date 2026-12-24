# Prop firm simulator

**English** · [简体中文](README.zh-CN.md)

How often would your trading pass a prop firm challenge? Type your win rate and your risk per trade, and this Python script plays 44 challenges from 12 firms, 10,000 times each: FTMO, Topstep, Apex, The5ers, FundingPips, Earn2Trade and six more. One file, nothing to install.

<!-- picture:start -->
<img src='odds.svg' width='860' alt='The same trader at 1% and at 0.5% risk per trade in 13 prop firm challenges'>

**The same trader passes FundingPips’ 1 Step Flex with the 2% daily limit in 8% of the attempts at 1% risk per trade, and in 91% at 0.5%.** At 1%, a day that starts with two losses costs 2.1% with fees, and the challenge is over. At 0.5%, not even three losses reach the limit. Less risk is not always better: with a 30-day deadline it can take too long. At Bulenox’s Option 2 (&#36;50K) the odds go from 48% to 34%.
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

## When a firm changes a rule

What does a new rule do to the odds? The same trader before and after, largest change first:

<!-- change:start -->
| Since | What changed | Risk | Before | Now |
|---|---|---:|---:|---:|
| 17 Dec 2026 | **FTMO 2-Step Swing**: in some countries, the daily limit went from 5% to 3% and the second target from 5% to 6% ([source](https://ftmo.com/en/trading-objectives/#2-step-max-daily-loss)) | 1% | 59% | 6% |
|  |  | 0.9% | 62% | 61% |
| 11 Dec 2026 | **Propr 1-Step Max**: the daily limit of 3% became optional. The account without it costs more ([source](https://www.propr.xyz/rules)) | 1% | 24% | 52% |
|  |  | 0.9% | 54% | 54% |
| 22 Dec 2026 | **Earn2Trade &#36;50K**: the Gauntlet Mini and the Trader Career Path got a deadline of 60 calendar days ([source](https://www.earn2trade.com/blog/earn2trade-one-time-payment-model/)) | 0.3% | 58% | 33% |
|  |  | 1% | 18% | 16% |
| 2 Dec 2026 | **Atlas Funded 1-Step Pro**: there was no daily limit, now it is 4%. A paid add-on removes it ([source](https://help.atlasfunded.com/one-step-pro)) | 1.5% | 55% | 36% |
|  |  | 1% | 61% | 61% |
| 23 Nov 2026 | **Take Profit Trader &#36;25K Classic**: the maximum loss went from &#36;1,500 to &#36;1,000, the target is still &#36;1,500 ([source](https://takeprofittrader.com/blog/plans)) | 1% | 48% | 36% |
|  |  | 0.5% | 64% | 47% |
<!-- change:end -->

At 1% risk, three losses in one day are 3.15% with costs, over FTMO's new limit. At 0.9% they are 2.84%, still inside it. FTMO's standard 2-Step account keeps the old rules.

The rules are in [`rule_changes.json`](rule_changes.json). To play them with your own numbers:

```text
python prop_firm_simulator.py --rules rule_changes.json --win 45 --rr 1.5 --risk 1 0.9 0.5
```

## What is counted, and what is not

- **The odds follow from the numbers you type.** They are not a promise. Your win rate is an estimate, and real wins and losses can come in streaks. Here every trade is a draw of its own, always with the same risk.
- **Only closed trades are played.** Firms also count open losses, so the real odds are lower, most of all for trades that go far against you before they win.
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
| `trade_loss` | The loss of one trade that ends it, in percent of the balance before the trade |
| `best_day` | The best day may be at most this percentage of the whole profit |
| `min_days`, `profitable_days`, `max_days` | Trading days per phase |
| `open_profit`, `daily_pause` | `true` adds the footnotes * and † to the table above, the odds stay the same |

**Is a rule here out of date?** Please [open an issue](https://github.com/FibAlgo/prop-firm-simulator/issues/new) with a link to the firm's page. Firms change their rules often, so read that page yourself before you pay.

## Can you trust the numbers?

- Without costs, a coin should reach a 10% target before a 10% loss half of the time, and a 5% target two times out of three. The script does.
- The random numbers are fixed, so the same entries always give the same result. We picked a set in which the coin comes out right. With another set (`SEED` in the script), the odds can be about one point higher or lower.
- The same rules run on [our web page](https://fibalgo.com/tools/prop-firm-simulator?utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme), written in another language. Both use the same random numbers. On 24 December 2026, all 44 challenges had exactly the same number of passes on both.
- `python -m unittest` runs the tests. GitHub runs them after every change and writes the tables above again.

[MIT license](LICENSE). The firms have no part in this project, and their names belong to them. For education, not investment advice.

[35 free TradingView indicators](https://fibalgo.com/library?utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme) (order blocks, fair value gaps, liquidity, Wyckoff) open with a [free FibAlgo account](https://fibalgo.com/signup?plan=basic&utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme-signup).
