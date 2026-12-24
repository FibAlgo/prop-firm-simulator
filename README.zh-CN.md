# Prop Firm 考核模拟器

[English](README.md) · **简体中文**

以你现在的交易水平，通过自营交易公司（Prop Firm）考核的概率有多大？输入胜率和单笔风险，这个 Python 脚本会把 12 家公司的 44 个考核各模拟 10,000 次，包括 FTMO、Topstep、Apex、The5ers、FundingPips、Earn2Trade 等。只有一个文件，无需安装任何库。

<!-- picture:start -->
<img src='odds-zh.svg' width='860' alt='同一个交易者在 13 个 Prop Firm 考核中的通过率：单笔风险 1% 与 0.5%'>

**同一个交易者参加 FundingPips 1 Step Flex（每日亏损上限 2%）：单笔风险 1% 时通过率为 8%，降到 0.5% 时为 91%。** 风险 1% 时，只要当天头两笔都亏，加上成本就是 2.1%，考核随即结束；风险 0.5% 时，一天三笔全亏也碰不到上限。但风险并不是越低越好：考核限时 30 天时，可能来不及达到盈利目标。Bulenox Option 2（&#36;50K）的通过率就从 48% 降到 34%。
<!-- picture:end -->

## 运行

```text
git clone https://github.com/FibAlgo/prop-firm-simulator
cd prop-firm-simulator
python prop_firm_simulator.py --win 45 --rr 1.5 --risk 1 0.5
```

需要 Python 3.9 或更高版本。跑完全部 44 个考核大约需要 10 到 20 秒。

| 参数 | 含义 | 默认值 |
|---|---|---|
| `--win 45` | 胜率（%） | 45 |
| `--rr 1.5` | 盈亏比：平均盈利 ÷ 平均亏损，不含成本 | 1.5 |
| `--risk 1 0.5` | 单笔风险，占初始余额的百分比，可以写多个 | 1 和 0.5 |
| `--trades 3` | 每天交易笔数 | 3 |
| `--costs 5` | 每笔交易的手续费、点差和滑点，占单笔风险的百分比 | 5 |
| `--details` | 同时显示规则、官方页面，以及各次模拟是怎么结束的 | |
| `--rules my.json` | [自己的考核规则](#添加考核) | `rules.json` |

只看某几家公司时，把名字写在最前面：

```text
python prop_firm_simulator.py ftmo topstep --details
```

## 全部 44 个考核

示例交易者是虚构的：胜率 45%，盈亏比 1.5，每天 3 笔，成本为单笔风险的 5%。按风险 1% 时的通过率排序。

<!-- table:start -->
| 考核 | 风险 1% | 风险 0.5% | 规则 | 官方页面（查阅日期） |
|---|---:|---:|---|---|
| FundingPips 2 Step Flex | 64% | 85% | 目标 10% → 8%；最大亏损 12%；每日亏损上限 4%（按当日开盘余额） | [2026-12-24](https://fundingpips.com/trading-objectives) |
| FundedNext Stellar 2-Step | 61% | 80% | 目标 8% → 5%；最大亏损 10%；每日亏损上限 5%；至少 5 个交易日 | [2026-12-24](https://help.fundednext.com/en/articles/17255124-stellar-2-step-challenge) |
| FundingPips 2 Step Standard, 5% daily limit | 61% | 80% | 目标 8% → 5%；最大亏损 10%；每日亏损上限 5%（按当日开盘余额）；至少 3 个交易日 | [2026-12-24](https://fundingpips.com/trading-objectives) |
| The5ers High Stakes Classic, up to &#36;25K | 61% | 80% | 目标 8% → 5%；最大亏损 10%；每日亏损上限 5%（按当日开盘余额）；至少 3 个盈利日 | [2026-12-24](https://the5ers.com/high-stakes/) |
| FTMO 2-Step | 59% | 79% | 目标 10% → 5%；最大亏损 10%；每日亏损上限 5%；至少 4 个交易日 | [2026-12-24](https://ftmo.com/en/trading-objectives/#2-step) |
| City Traders Imperium 2-Step | 59% | 79% | 目标 10% → 5%；最大亏损 10%；每日亏损上限 5%；至少 3 个盈利日 | [2026-12-24](https://citytradersimperium.com/helpcenter/articles/12878066-2-step-challenge/) |
| Mubite Two-Step Pro with 10% add-on | 59% | 79% | 目标 10% → 5%；最大亏损 10%；每日亏损上限 5%（按当日开盘余额）；单笔亏损达 3% 即失败；至少 3 个盈利日 | [2026-12-24](https://mubite.com/en/challengeRules) |
| The5ers High Stakes New, up to &#36;25K | 59% | 79% | 目标 10% → 5%；最大亏损 10%；每日亏损上限 5%（按当日开盘余额）；至少 3 个盈利日 | [2026-12-24](https://the5ers.com/high-stakes/) |
| The5ers Hyper Growth † | 58% | 73% | 目标 10%；最大亏损 6% | [2026-12-24](https://the5ers.com/hyper-growth/) |
| The5ers High Stakes Classic, &#36;50K or &#36;100K | 52% | 71% | 目标 8% → 5%；最大亏损 8%；每日亏损上限 4%（按当日开盘余额）；至少 3 个盈利日 | [2026-12-24](https://the5ers.com/high-stakes/) |
| Mubite Two-Step Pro | 50% | 70% | 目标 10% → 5%；最大亏损 8%；每日亏损上限 5%（按当日开盘余额）；单笔亏损达 3% 即失败；至少 3 个盈利日 | [2026-12-24](https://mubite.com/en/challengeRules) |
| The5ers High Stakes New, &#36;50K or &#36;100K | 50% | 70% | 目标 10% → 5%；最大亏损 8%；每日亏损上限 4%（按当日开盘余额）；至少 3 个盈利日 | [2026-12-24](https://the5ers.com/high-stakes/) |
| Bulenox Option 2 &#36;50K † | 48% | 34% | 目标 6%；最大亏损 5%，每日收盘后随最高余额上移；最多 21 个交易日 | [2026-12-24](https://bulenox.com/help-center/qualification) |
| Bulenox Option 1 &#36;50K \* | 44% | 34% | 目标 6%；最大亏损 5%，每笔交易后随最高余额上移；最多 21 个交易日 | [2026-12-24](https://bulenox.com/help-center/qualification) |
| Lucid Trading LucidPro &#36;50K † | 41% | 47% | 目标 6%；最大亏损 4%，每日收盘后随最高余额上移，升到初始余额 +0.2% 为止 | [2026-12-24](https://support.lucidtrading.com/en/articles/12890029-lucidpro-evaluation-account) |
| Tradeify Growth Gauntlet &#36;25K or &#36;50K † | 40% | 45% | 目标 6%；最大亏损 4%，每日收盘后随最高余额上移 | [2026-12-24](https://help.tradeify.co/en/articles/19080820-growth-gauntlet-faq) |
| Topstep &#36;50K † | 37% | 47% | 目标 6%；最大亏损 4%，每日收盘后随最高余额上移，升到初始余额为止；最佳单日不超过总盈利的 55%；至少 2 个交易日 | [2026-12-24](https://help.topstep.com/en/articles/8284197-trading-combine-parameters) |
| Tradeify Growth Gauntlet &#36;100K † | 37% | 39% | 目标 6%；最大亏损 3.5%，每日收盘后随最高余额上移 | [2026-12-24](https://help.tradeify.co/en/articles/19080820-growth-gauntlet-faq) |
| Apex &#36;50K Intraday \* | 35% | 32% | 目标 6%；最大亏损 4%，每笔交易后随最高余额上移；最多 21 个交易日 | [2026-12-24](https://apextraderfunding.com/help-center/evaluation-accounts-ea/intraday-trailing-drawdown-evaluations/) |
| City Traders Imperium 1-Step | 35% | 44% | 目标 8%；最大亏损 5%，每笔交易后随最高余额上移；至少 3 个盈利日 | [2026-12-24](https://citytradersimperium.com/helpcenter/articles/12878004-1-step-challenge/) |
| Lucid Trading LucidPro &#36;100K or &#36;150K † | 34% | 38% | 目标 6%；最大亏损 3%，每日收盘后随最高余额上移，升到初始余额 +0.1% 为止 | [2026-12-24](https://support.lucidtrading.com/en/articles/12890029-lucidpro-evaluation-account) |
| Lucid Trading LucidFlex &#36;50K † | 32% | 47% | 目标 6%；最大亏损 4%，每日收盘后随最高余额上移，升到初始余额 +0.2% 为止；最佳单日不超过总盈利的 40% | [2026-12-24](https://support.lucidtrading.com/en/articles/12945790-lucidflex-evaluation-account) |
| Earn2Trade Access &#36;25K or &#36;50K | 32% | 46% | 目标 6%；最大亏损 4%，每日收盘后随最高余额上移，升到初始余额为止；最佳单日不超过总盈利的 40%；最多 42 个交易日 | [2026-12-24](https://www.earn2trade.com/access) |
| Topstep &#36;100K or &#36;150K † | 31% | 38% | 目标 6%；最大亏损 3%，每日收盘后随最高余额上移，升到初始余额为止；最佳单日不超过总盈利的 55%；至少 2 个交易日 | [2026-12-24](https://help.topstep.com/en/articles/8284197-trading-combine-parameters) |
| Bulenox Option 2 &#36;100K or &#36;150K † | 30% | 28% | 目标 6%；最大亏损 3%，每日收盘后随最高余额上移；最多 21 个交易日 | [2026-12-24](https://bulenox.com/help-center/qualification) |
| Mubite One-Step Lite | 28% | 62% | 目标 8%；最大亏损 4%；每日亏损上限 3%（按当日开盘余额）；单笔亏损达 3% 即失败；至少 5 个盈利日 | [2026-12-24](https://mubite.com/en/challengeRules) |
| Lucid Trading LucidFlex &#36;100K or &#36;150K † | 27% | 38% | 目标 6%；最大亏损 3%，每日收盘后随最高余额上移，升到初始余额 +0.1% 为止；最佳单日不超过总盈利的 40% | [2026-12-24](https://support.lucidtrading.com/en/articles/12945790-lucidflex-evaluation-account) |
| Earn2Trade Access &#36;100K or &#36;150K | 27% | 37% | 目标 6%；最大亏损 3%，每日收盘后随最高余额上移，升到初始余额为止；最佳单日不超过总盈利的 40%；最多 42 个交易日 | [2026-12-24](https://www.earn2trade.com/access) |
| Tradeify Select &#36;25K or &#36;50K | 25% | 45% | 目标 6%；最大亏损 4%，每日收盘后随最高余额上移；最佳单日不超过总盈利的 40% | [2026-12-24](https://help.tradeify.co/en/articles/12853921-select-evaluation-accounts) |
| Mubite One-Step Pro | 24% | 73% | 目标 10%；最大亏损 6%；每日亏损上限 3%（按当日开盘余额）；单笔亏损达 3% 即失败；至少 3 个盈利日 | [2026-12-24](https://mubite.com/en/challengeRules) |
| The5ers Pro Growth | 24% | 73% | 目标 10%；最大亏损 6%；每日亏损上限 3%（按当日开盘余额）；至少 3 个盈利日 | [2026-12-24](https://the5ers.com/faqs/what-is-the-drawdown-rule-for-progrowth/) |
| Bulenox Option 1 &#36;100K or &#36;150K \* | 24% | 26% | 目标 6%；最大亏损 3%，每笔交易后随最高余额上移；最多 21 个交易日 | [2026-12-24](https://bulenox.com/help-center/qualification) |
| FundingPips 1 Step Flex, 3% daily limit | 22% | 91% | 目标 12%；最大亏损 12%；每日亏损上限 3%（按当日开盘余额） | [2026-12-24](https://fundingpips.com/trading-objectives) |
| The5ers Bootcamp | 21% | 36% | 目标 6% → 6% → 6%；最大亏损 5% | [2026-12-24](https://the5ers.com/bootcamp/) |
| FTMO 1-Step | 17% | 76% | 目标 10%；最大亏损 10%，每日收盘后随最高余额上移；每日亏损上限 3%；最佳单日不超过总盈利的 50% | [2026-12-24](https://ftmo.com/en/trading-objectives/#1-step) |
| Tradeify Select &#36;100K or &#36;150K | 17% | 32% | 目标 6%；最大亏损 3%，每日收盘后随最高余额上移；最佳单日不超过总盈利的 40% | [2026-12-24](https://help.tradeify.co/en/articles/12853921-select-evaluation-accounts) |
| Earn2Trade Gauntlet Mini &#36;50K | 16% | 40% | 目标 6%；最大亏损 4%，每日收盘后随最高余额上移，升到初始余额为止；每日亏损上限 2.2%；最佳单日不超过总盈利的 30%；最多 42 个交易日 | [2026-12-24](https://help.earn2trade.com/en/articles/5941958-what-are-the-evaluation-rules) |
| Earn2Trade Gauntlet Mini &#36;100K | 16% | 37% | 目标 6%；最大亏损 3.5%，每日收盘后随最高余额上移，升到初始余额为止；每日亏损上限 2.2%；最佳单日不超过总盈利的 30%；最多 42 个交易日 | [2026-12-24](https://help.earn2trade.com/en/articles/5941958-what-are-the-evaluation-rules) |
| Earn2Trade Gauntlet Mini &#36;150K | 16% | 33% | 目标 6%；最大亏损 3%，每日收盘后随最高余额上移，升到初始余额为止；每日亏损上限 2.2%；最佳单日不超过总盈利的 30%；最多 42 个交易日 | [2026-12-24](https://help.earn2trade.com/en/articles/5941958-what-are-the-evaluation-rules) |
| Earn2Trade Trader Career Path &#36;25K | 15% | 49% | 目标 7%；最大亏损 6%，每日收盘后随最高余额上移，升到初始余额为止；每日亏损上限 2.2%；最佳单日不超过总盈利的 30%；最多 42 个交易日 | [2026-12-24](https://help.earn2trade.com/en/articles/5941958-what-are-the-evaluation-rules) |
| FundingPips 2 Step Pro | 12% | 59% | 目标 6% → 6%；最大亏损 6%；每日亏损上限 3%（按当日开盘余额） | [2026-12-24](https://fundingpips.com/trading-objectives) |
| FundingPips 2 Step Standard, 3% daily limit | 11% | 80% | 目标 8% → 5%；最大亏损 10%；每日亏损上限 3%（按当日开盘余额） | [2026-12-24](https://fundingpips.com/trading-objectives) |
| FundingPips 1 Step Labs 001 | 10% | 8% | 目标 5%；最大亏损 3%，每日收盘后随最高余额上移，升到初始余额为止；每日亏损上限 1%（按当日开盘余额） | [2026-12-24](https://fundingpips.com/trading-objectives) |
| FundingPips 1 Step Flex, 2% daily limit | 8% | 91% | 目标 12%；最大亏损 12%；每日亏损上限 2%（按当日开盘余额） | [2026-12-24](https://fundingpips.com/trading-objectives) |
<!-- table:end -->

\* 浮动盈利也会抬高这条亏损线，因此实际通过率更低。<br>
† 另有每日亏损上限，但触及后只暂停当天交易，不会导致失败，因此没有计入。Topstep 和 Lucid Trading 的这一上限是可选的。

Apex 的页面在我们所在的国家打不开，我们是通过搜索引擎查阅的。

这不是“最佳公司”排名：价格、出金规则和公司本身都不在计算之内。fibalgo.com 的其他页面有 FundedNext 的返佣（affiliate）链接，本页没有任何返佣链接。

## 公司改了规则，通过率会变多少？

同一个交易者，规则变化前后的通过率，变化最大的排在最前面：

<!-- change:start -->
| 生效日期 | 变化 | 单笔风险 | 之前 | 现在 |
|---|---|---:|---:|---:|
| 2026-12-17 | **FTMO 2-Step Swing**：部分国家的每日亏损上限从 5% 降到 3%，第二阶段目标从 5% 升到 6% ([来源](https://ftmo.com/en/trading-objectives/#2-step-max-daily-loss)) | 1% | 59% | 6% |
|  |  | 0.9% | 62% | 61% |
| 2026-12-11 | **Propr 1-Step Max**：3% 的每日亏损上限改为可选，不带上限的账户价格更高 ([来源](https://www.propr.xyz/rules)) | 1% | 24% | 52% |
|  |  | 0.9% | 54% | 54% |
| 2026-12-22 | **Earn2Trade &#36;50K**：Gauntlet Mini 和 Trader Career Path 增加了 60 个自然日的期限 ([来源](https://www.earn2trade.com/blog/earn2trade-one-time-payment-model/)) | 0.3% | 58% | 33% |
|  |  | 1% | 18% | 16% |
| 2026-12-02 | **Atlas Funded 1-Step Pro**：原来没有每日亏损上限，现在是 4%，付费可取消 ([来源](https://help.atlasfunded.com/one-step-pro)) | 1.5% | 55% | 36% |
|  |  | 1% | 61% | 61% |
| 2026-11-23 | **Take Profit Trader &#36;25K Classic**：最大亏损从 &#36;1,500 降到 &#36;1,000，盈利目标仍是 &#36;1,500 ([来源](https://takeprofittrader.com/blog/plans)) | 1% | 48% | 36% |
|  |  | 0.5% | 64% | 47% |
<!-- change:end -->

风险 1% 时，一天三笔全亏，加上成本是 3.15%，超过了 FTMO 的新上限；风险 0.9% 时是 2.84%，仍在上限之内。FTMO 标准版 2-Step 账户的规则没有变。

这些规则在 [`rule_changes.json`](rule_changes.json) 里。用自己的数字来算：

```text
python prop_firm_simulator.py --rules rule_changes.json --win 45 --rr 1.5 --risk 1 0.9 0.5
```

## 哪些算进去了，哪些没有

- **通过率由你输入的数字决定，不是承诺。** 胜率本身只是估计，真实交易也可能连赢或连亏。这里每笔交易都独立随机，单笔风险始终不变。
- **只计算已平仓的交易。** 公司还会计入浮动亏损，所以实际通过率更低；先大幅浮亏再盈利的交易影响最大。
- **期限：** 30 个自然日按 21 个交易日计算，60 个自然日按 42 个。没有期限的考核，模拟到 500 个交易日为止。
- **最少交易日**只会让考核变长，不会导致失败。盈利日按交易日计算。

## 添加考核

把规则写进自己的文件，用 `--rules` 指定。所有数字都是占初始余额的百分比。

```json
[{"name": "My firm", "targets": [8, 5], "max_loss": 8, "trailing": "day", "stops_at": 0, "daily_loss": 4, "best_day": 40}]
```

| 字段 | 含义 |
|---|---|
| `targets` | 每个阶段的盈利目标，一到四个 |
| `max_loss` | 达到这个亏损，考核结束 |
| `trailing` | `"day"`：亏损线跟随每日收盘后的最高余额；`"trade"`：跟随每笔交易后的最高余额。亏损线固定不动时不写 |
| `stops_at` | 移动的亏损线升到这里为止：`0` 是初始余额，`0.2` 是初始余额以上 0.2% |
| `daily_loss` | 单日亏损达到这个数，考核结束。如果按当日开盘余额计算，加上 `"daily_from": "opening"` |
| `trade_loss` | 单笔亏损达到这个数，考核结束（占该笔交易前余额的百分比） |
| `best_day` | 最佳单日盈利最多占总盈利的百分比（一致性规则） |
| `min_days`、`profitable_days`、`max_days` | 每个阶段的最少交易日、最少盈利日、最多交易日 |
| `open_profit`、`daily_pause` | 写 `true` 只会在上面的表格里加上 * 和 † 标记，不影响通过率 |

**发现规则过期了？** 请[提交 issue](https://github.com/FibAlgo/prop-firm-simulator/issues/new)，附上官方页面链接，中文也可以。公司经常改规则，付款前请自己再看一遍官方页面。

## 结果可信吗？

- 不计成本时，抛硬币式的交易先到 +10% 还是先到 −10% 的概率各为一半；先到 +5% 而不是 −10% 的概率是三分之二。脚本算出来的结果与此一致。
- 随机数是固定的，所以同样的输入每次结果都相同。我们选用的是抛硬币结果正好准确的一组；换一组随机数（脚本里的 `SEED`），通过率可能高或低约 1 个百分点。
- 同样的规则也在[我们的网页版](https://fibalgo.com/tools/prop-firm-simulator?utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme-zh)（英文）上运行，用另一种编程语言写成。两边使用同一组随机数：2026 年 12 月 24 日核对时，44 个考核的通过次数完全相同。
- 运行测试：`python -m unittest`。每次修改后，GitHub 会自动运行测试并重新生成上面的表格。

[MIT 许可证](LICENSE)。这些公司没有参与本项目，名称归各公司所有。仅供学习，不构成投资建议。

注册[免费的 FibAlgo 账户](https://fibalgo.com/zh/signup?plan=basic&utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme-zh-signup)，即可使用 [35 个免费的 TradingView 指标](https://fibalgo.com/zh/library?utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme-zh)（订单块、公允价值缺口、流动性、威科夫）。
