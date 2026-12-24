# Prop Firm 考核模拟器

[English](README.md) · **简体中文**

输入胜率和单笔风险，看看你通过各家 Prop Firm（自营交易公司）考核的概率有多大：FTMO、Topstep、Apex、The5ers、FundingPips 等 12 家公司，共 44 个考核。只有一个 Python 文件，无需安装任何库。不会 Python？可以[直接在浏览器里试](https://fibalgo.com/tools/prop-firm-simulator?utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme-zh-top)，一次算一个考核。

<!-- short:start -->
- **我们找到六家公布了考核通过率、当时规则也查得到的 Prop Firm，通过率从 9% 到 36% 不等。规则相同，但每笔输赢都靠抛硬币决定，模拟通过率是 7% 到 29%。** 前一组数字来自各公司自己的页面。两组数字的范围有重叠，但这不代表交易者在瞎猜。[逐家对比](#真实通过率与抛硬币) · [如果整场比赛的人都抛硬币呢？](#如果所有人都抛硬币)
- **一个平均下来能赚钱的交易者（胜率 45%，盈亏比 1.5，每天 3 笔）参加 FundingPips 1 Step Flex：单笔风险 1% 时，模拟通过率为 8%；0.5% 时为 91%。** 风险 1% 时，只要有一天头两笔都亏，加上成本就是 2.1%，超过 2% 的每日亏损上限；风险 0.5% 时，一天三笔全亏也碰不到。[换成交易比赛，结果就不一样了](#比赛还是考核)
- **Bulenox 的同一个 &#36;50K 考核有两种移动回撤可选，原价、目标和 &#36;2,500 的回撤额度都一样。单笔风险 1% 时，如果浮动盈利也会抬高回撤线，这个交易者的通过率是 35%；如果回撤线只在每日收盘后上移，是 44%。** 两个数字都计入了浮动亏损。[实时移动回撤还是日终移动回撤？](#实时移动回撤还是日终移动回撤)
- **考 FTMO 1-Step，单笔风险 1% 时，这个交易者只要连亏两笔当天就停手，通过率就从 17% 升到 61%。** 一天三笔全亏，加上成本是 3.15%，超过 3% 的每日亏损上限，会直接出局。风险 0.9% 时还在上限之内，停不停手没有差别。[什么时候停手有用，什么时候没用](#连亏两笔就停手) · [全部 19 项规则变化](rule-changes.zh-CN.md)

除各公司自己公布的通过率外，这里都是模拟结果：各模拟 10,000 次，每天 3 笔，成本为单笔风险的 5%。除注明计入浮动亏损的地方外，只按已平仓的盈亏计算。交易者是虚构的；抛硬币为胜率 50%，盈亏比 1，单笔风险 1%（Earn2Trade 为 0.5%）。
<!-- short:end -->

<!-- picture:start -->
<img src='odds-zh.svg' width='860' alt='同一个交易者在 13 个 Prop Firm 考核中的通过率：单笔风险 1% 与 0.5%'>

**风险不是越低越好。** Bulenox 的 Option 2（&#36;50K）限时 30 天。单笔风险 0.5% 时，这个交易者常常来不及达标，通过率是 34%；单笔风险 1% 时是 48%。

图中的 Apex 计入了浮动盈利和浮动亏损，因为浮动盈利也会抬高它的回撤线。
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
| `--stop-after 2` | 当天连亏这么多笔后停手 | 不停手 |
| `--open-losses` | 所有考核都计入每笔交易的浮动亏损 | 只有标 \* 的考核计入 |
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
| Lucid Trading LucidPro &#36;50K † | 41% | 47% | 目标 6%；最大亏损 4%，每日收盘后随最高余额上移，升到初始余额 +0.2% 为止 | [2026-12-24](https://support.lucidtrading.com/en/articles/12890029-lucidpro-evaluation-account) |
| Tradeify Growth Gauntlet &#36;25K or &#36;50K † | 40% | 45% | 目标 6%；最大亏损 4%，每日收盘后随最高余额上移 | [2026-12-24](https://help.tradeify.co/en/articles/19080820-growth-gauntlet-faq) |
| Topstep &#36;50K † | 37% | 47% | 目标 6%；最大亏损 4%，每日收盘后随最高余额上移，升到初始余额为止；最佳单日不超过总盈利的 55%；至少 2 个交易日 | [2026-12-24](https://help.topstep.com/en/articles/8284197-trading-combine-parameters) |
| Tradeify Growth Gauntlet &#36;100K † | 37% | 39% | 目标 6%；最大亏损 3.5%，每日收盘后随最高余额上移 | [2026-12-24](https://help.tradeify.co/en/articles/19080820-growth-gauntlet-faq) |
| Bulenox Option 1 &#36;50K \* | 35% | 33% | 目标 6%；最大亏损 5%，随最高净值上移（浮动盈利也算）；最多 21 个交易日 | [2026-12-24](https://bulenox.com/help-center/qualification) |
| City Traders Imperium 1-Step | 35% | 44% | 目标 8%；最大亏损 5%，每笔交易后随最高余额上移；至少 3 个盈利日 | [2026-12-24](https://citytradersimperium.com/helpcenter/articles/12878004-1-step-challenge/) |
| Lucid Trading LucidPro &#36;100K or &#36;150K † | 34% | 38% | 目标 6%；最大亏损 3%，每日收盘后随最高余额上移，升到初始余额 +0.1% 为止 | [2026-12-24](https://support.lucidtrading.com/en/articles/12890029-lucidpro-evaluation-account) |
| Lucid Trading LucidFlex &#36;50K † | 32% | 47% | 目标 6%；最大亏损 4%，每日收盘后随最高余额上移，升到初始余额 +0.2% 为止；最佳单日不超过总盈利的 40% | [2026-12-24](https://support.lucidtrading.com/en/articles/12945790-lucidflex-evaluation-account) |
| Earn2Trade Access &#36;25K or &#36;50K | 32% | 46% | 目标 6%；最大亏损 4%，每日收盘后随最高余额上移，升到初始余额为止；最佳单日不超过总盈利的 40%；最多 42 个交易日 | [2026-12-24](https://www.earn2trade.com/access) |
| Topstep &#36;100K or &#36;150K † | 31% | 38% | 目标 6%；最大亏损 3%，每日收盘后随最高余额上移，升到初始余额为止；最佳单日不超过总盈利的 55%；至少 2 个交易日 | [2026-12-24](https://help.topstep.com/en/articles/8284197-trading-combine-parameters) |
| Bulenox Option 2 &#36;100K or &#36;150K † | 30% | 28% | 目标 6%；最大亏损 3%，每日收盘后随最高余额上移；最多 21 个交易日 | [2026-12-24](https://bulenox.com/help-center/qualification) |
| Mubite One-Step Lite | 28% | 62% | 目标 8%；最大亏损 4%；每日亏损上限 3%（按当日开盘余额）；单笔亏损达 3% 即失败；至少 5 个盈利日 | [2026-12-24](https://mubite.com/en/challengeRules) |
| Lucid Trading LucidFlex &#36;100K or &#36;150K † | 27% | 38% | 目标 6%；最大亏损 3%，每日收盘后随最高余额上移，升到初始余额 +0.1% 为止；最佳单日不超过总盈利的 40% | [2026-12-24](https://support.lucidtrading.com/en/articles/12945790-lucidflex-evaluation-account) |
| Earn2Trade Access &#36;100K or &#36;150K | 27% | 37% | 目标 6%；最大亏损 3%，每日收盘后随最高余额上移，升到初始余额为止；最佳单日不超过总盈利的 40%；最多 42 个交易日 | [2026-12-24](https://www.earn2trade.com/access) |
| Apex &#36;50K Intraday \* | 25% | 29% | 目标 6%；最大亏损 4%，随最高净值上移（浮动盈利也算）；最多 21 个交易日 | [2026-12-24](https://apextraderfunding.com/help-center/evaluation-accounts-ea/intraday-trailing-drawdown-evaluations/) |
| Tradeify Select &#36;25K or &#36;50K | 25% | 45% | 目标 6%；最大亏损 4%，每日收盘后随最高余额上移；最佳单日不超过总盈利的 40% | [2026-12-24](https://help.tradeify.co/en/articles/12853921-select-evaluation-accounts) |
| Mubite One-Step Pro | 24% | 73% | 目标 10%；最大亏损 6%；每日亏损上限 3%（按当日开盘余额）；单笔亏损达 3% 即失败；至少 3 个盈利日 | [2026-12-24](https://mubite.com/en/challengeRules) |
| The5ers Pro Growth | 24% | 73% | 目标 10%；最大亏损 6%；每日亏损上限 3%（按当日开盘余额）；至少 3 个盈利日 | [2026-12-24](https://the5ers.com/faqs/what-is-the-drawdown-rule-for-progrowth/) |
| FundingPips 1 Step Flex, 3% daily limit | 22% | 91% | 目标 12%；最大亏损 12%；每日亏损上限 3%（按当日开盘余额） | [2026-12-24](https://fundingpips.com/trading-objectives) |
| The5ers Bootcamp | 21% | 36% | 目标 6% → 6% → 6%；最大亏损 5% | [2026-12-24](https://the5ers.com/bootcamp/) |
| FTMO 1-Step | 17% | 76% | 目标 10%；最大亏损 10%，每日收盘后随最高余额上移；每日亏损上限 3%；最佳单日不超过总盈利的 50% | [2026-12-24](https://ftmo.com/en/trading-objectives/#1-step) |
| Tradeify Select &#36;100K or &#36;150K | 17% | 32% | 目标 6%；最大亏损 3%，每日收盘后随最高余额上移；最佳单日不超过总盈利的 40% | [2026-12-24](https://help.tradeify.co/en/articles/12853921-select-evaluation-accounts) |
| Earn2Trade Gauntlet Mini &#36;50K | 16% | 40% | 目标 6%；最大亏损 4%，每日收盘后随最高余额上移，升到初始余额为止；每日亏损上限 2.2%；最佳单日不超过总盈利的 30%；最多 42 个交易日 | [2026-12-24](https://help.earn2trade.com/en/articles/5941958-what-are-the-evaluation-rules) |
| Earn2Trade Gauntlet Mini &#36;100K | 16% | 37% | 目标 6%；最大亏损 3.5%，每日收盘后随最高余额上移，升到初始余额为止；每日亏损上限 2.2%；最佳单日不超过总盈利的 30%；最多 42 个交易日 | [2026-12-24](https://help.earn2trade.com/en/articles/5941958-what-are-the-evaluation-rules) |
| Earn2Trade Gauntlet Mini &#36;150K | 16% | 33% | 目标 6%；最大亏损 3%，每日收盘后随最高余额上移，升到初始余额为止；每日亏损上限 2.2%；最佳单日不超过总盈利的 30%；最多 42 个交易日 | [2026-12-24](https://help.earn2trade.com/en/articles/5941958-what-are-the-evaluation-rules) |
| Bulenox Option 1 &#36;100K or &#36;150K \* | 15% | 20% | 目标 6%；最大亏损 3%，随最高净值上移（浮动盈利也算）；最多 21 个交易日 | [2026-12-24](https://bulenox.com/help-center/qualification) |
| Earn2Trade Trader Career Path &#36;25K | 15% | 49% | 目标 7%；最大亏损 6%，每日收盘后随最高余额上移，升到初始余额为止；每日亏损上限 2.2%；最佳单日不超过总盈利的 30%；最多 42 个交易日 | [2026-12-24](https://help.earn2trade.com/en/articles/5941958-what-are-the-evaluation-rules) |
| FundingPips 2 Step Pro | 12% | 59% | 目标 6% → 6%；最大亏损 6%；每日亏损上限 3%（按当日开盘余额） | [2026-12-24](https://fundingpips.com/trading-objectives) |
| FundingPips 2 Step Standard, 3% daily limit | 11% | 80% | 目标 8% → 5%；最大亏损 10%；每日亏损上限 3%（按当日开盘余额） | [2026-12-24](https://fundingpips.com/trading-objectives) |
| FundingPips 1 Step Labs 001 | 10% | 8% | 目标 5%；最大亏损 3%，每日收盘后随最高余额上移，升到初始余额为止；每日亏损上限 1%（按当日开盘余额） | [2026-12-24](https://fundingpips.com/trading-objectives) |
| FundingPips 1 Step Flex, 2% daily limit | 8% | 91% | 目标 12%；最大亏损 12%；每日亏损上限 2%（按当日开盘余额） | [2026-12-24](https://fundingpips.com/trading-objectives) |
<!-- table:end -->

\* 浮动盈利也会抬高这条回撤线，所以这里计入了浮动盈利和浮动亏损。其他各行只按已平仓的盈亏计算。<br>
† 另有每日亏损上限，但触及后只暂停当天交易，不会导致失败，因此没有计入。Topstep 和 Lucid Trading 的这一上限是可选的。

Apex 的页面在我们所在的国家打不开，我们是通过搜索引擎查阅的。

这不是“最佳公司”排名：价格、出金规则和公司本身都不在计算之内。fibalgo.com 的其他页面有 FundedNext 的返佣（affiliate）链接，本页没有任何返佣链接。

## 真实通过率与抛硬币

我们找到六家公布了考核通过率、当时规则也查得到的 Prop Firm，并按同一时期的规则模拟了抛硬币。截至 2026 年 12 月 24 日：

| 公司与时期 | 公司自己公布的通过率 | 抛硬币，规则相同 |
|---|---:|---:|
| Topstep，2025 年 | [16.8%](https://www.topstep.com/topstep-prop) | 17–21% |
| Tradeify，2025 年 8 月至 2026 年 7 月 | [17.2%](https://tradeify.co/select-plan) | 11–21% |
| Take Profit Trader，2025 年 | [36.2%](https://takeprofittrader.com/) | 17–29% |
| Earn2Trade，2025 年 | [8.9%](https://www.earn2trade.com/non-us) | 11–14%（单笔风险 0.5%） |
| Hypernova Tight，最近 90 天 | [19.6%](https://hypernova.xyz/stats) | 11% |
| Hypernova Low，最近 90 天 | [22.1%](https://hypernova.xyz/stats) | 10% |
| Hypernova Medium，最近 90 天 | [30.6%](https://hypernova.xyz/stats) | 23% |
| Propr 1-Step，2026 年 2 月以来 | [17.4%](https://www.propr.xyz/transparency) | 7–11% |
| Propr 2-Step，2026 年 2 月以来 | [15.7%](https://www.propr.xyz/transparency) | 7% |

如果一家公司不同规模或方案的账户规则不同，抛硬币的结果就是一个范围。

- **两组数字的范围有重叠，但这不代表交易者在瞎猜。** 没有交易优势的人最多能过多少，规则已经决定了。以 Hypernova Tight 为例，目标 9%，亏损上限 3%：不管单笔风险多大，大约四次里最多过一次，这还没算交易成本。
- **各家的统计口径不同。** Topstep、Tradeify 和 Earn2Trade 除以已开始的考核（Earn2Trade 按新订阅计），中途放弃的也算没通过。Hypernova 和 Propr 只除以已结束的考核。Take Profit Trader 只写了“所有考核”。
- **抛硬币的结果取决于我们的假设：** 胜率 50%，盈亏比 1，每天 3 笔，单笔风险 1%，成本为单笔风险的 5%，只计算已平仓的交易。成本为 10% 时，通过率是 2% 到 19%。加上 `--open-losses`，把浮动亏损也算上，通过率是 6% 到 27%。
- **Earn2Trade 这一行用的是单笔风险 0.5%，** 因为它的每日亏损上限是 2.2%。风险 1% 时，两笔亏损加上成本已经是 2.1%，第三笔只要稍有浮亏，考核就会结束。算上浮动亏损，单笔风险 1% 时抛硬币的通过率为 3–4%，0.5% 时为 10–14%。
- **规则来源：** 各时期的规则和出处都在 [`pass_rates.json`](pass_rates.json) 里，大多是公司帮助页面的存档。Earn2Trade 的网站没有存档，2025 年的规则取自 TradingFinder 的表格。我们借助 [TradingLookup 的表格](https://huggingface.co/datasets/TradingLookup/prop-firms-pass-and-payout-rates)（CC BY 4.0）和 [The Prop Journalist 的名单](https://thepropjournalist.com/analysis/prop-firm-pass-rates/)找到了这些公司。我们不推荐其中任何一家。

```text
python prop_firm_simulator.py --rules pass_rates.json --win 50 --rr 1 --risk 1 0.5 --details
```

<!-- coin:start -->
同样靠抛硬币，考 8 次现在的 FTMO 2-Step，大约能过 1 次（两个阶段都过）。如果没有交易成本，大约 3 次能过 1 次：第一阶段要赚 10%，平均要做约 100 笔，光是成本就占账户的 5%。
<!-- coin:end -->

## 实时移动回撤还是日终移动回撤？

Bulenox 的 Qualification 账户有[两种移动回撤](https://bulenox.com/accounts-pricing)可选。原价、目标和回撤额度都一样，购买后不能更换。Option 1 的回撤线实时跟随账户的最高净值上移，浮动盈利也算；Option 2 的回撤线只在每日收盘后上移。两个虚构的交易者通过 &#36;50K 考核的概率如下：

<!-- drawdown:start -->
| 交易者 | 单笔风险 | Option 1：浮动盈利也抬高回撤线 | Option 2：回撤线只在每日收盘后上移 |
|---|---:|---:|---:|
| 胜率 45%，盈亏比 1.5 | 1% | 35% | 44% |
| 胜率 45%，盈亏比 1.5 | 0.5% | 33% | 34% |
| 胜率 40%，盈亏比 2 | 1% | 39% | 52% |
| 胜率 40%，盈亏比 2 | 0.5% | 50% | 53% |

两列都计入了浮动亏损。在全部考核的表格里，Option 2 是 48%，因为那里没有计入浮动亏损。
<!-- drawdown:end -->

- **Option 1 为什么更难？** 一笔交易先有浮盈、最后打到止损，在两种账户里亏的钱一样多。但如果这笔浮盈曾让账户净值创下新高，Option 1 的回撤线也已经跟着上移，剩下的空间就更小。
- **单笔风险 0.5% 时，差距为什么几乎消失？** 亏损笔数要多一倍才会碰到回撤线，而考核只有 30 天，很多模拟还没碰到回撤线，时间就到了。
- **日终移动回撤总是更容易吗？** 不是。有些公司的日终回撤账户另有每日亏损上限，一旦触及，考核就会失败。单笔风险 1% 时，这可能比实时移动回撤更难。
- **哪些没有计入？** Option 2 还有 2.2% 的每日亏损上限，触及后当天停止交易，对上面通过率的影响不到 1 个百分点。另外，在 Option 2 里，账户增长后合约数上限才会提高。

这是模拟结果，不是购买建议。

```text
python prop_firm_simulator.py bulenox --open-losses
python prop_firm_simulator.py bulenox --open-losses --win 40 --rr 2
```

## 比赛还是考核？

有些 Prop Firm 会举办免费的交易比赛，亏损上限和考核差不多。以 [FundedNext 的比赛](https://fundednext.com/competition)为例，单日亏损超过 5%（浮动亏损也算）或总亏损超过 10% 就会出局。比赛要在固定日期前赚得尽量多；考核的目标低一些，而且往往没有期限。所以提高单笔风险，对两者的影响并不一样。我们用同一个虚构的交易者各模拟了 10,000 次：胜率 45%，盈亏比 1.5，每天 3 笔，成本为单笔风险的 5%。下面是他在这种比赛里赚到 20% 的概率，以及通过亏损上限相同的两阶段考核的概率：

<!-- contest:start -->
| 单笔风险 | 两周比赛：赚到 20% | 一个月比赛：赚到 20% | 两阶段考核：目标 8% → 5% |
|---:|---:|---:|---:|
| 0.75% | <1% | 3% | 67% |
| 1% | <1% | 11% | 59% |
| 1.5% | 9% | 29% | 50% |
| 2% | 10% | 11% | 19% |
| 3% | 12% | 12% | 18% |

三列都计入了浮动亏损。一个月按 22 个交易日计算，两周按 10 个。

- **在一个月的比赛里，单笔风险 1.5% 时，这个交易者有 29% 的概率赚到 20%；风险 2% 时只有 11%。** 一天三笔全亏，加上成本，风险 1.5% 时是 4.7%，还在 5% 的每日亏损上限之内；风险 2% 时是 6.3%，直接出局。分界点在 1.6% 左右。两周的比赛里几乎没有差别：9% 和 10%。
- **在这个考核里，风险越低越好。** 它没有期限，所以单笔风险越低，这个交易者的通过率越高。而在一个月的比赛里，风险 1% 时有 71% 的模拟还没分出结果，时间就到了。
- **每天只做两笔时，分界点在 2.4% 左右。** 风险 2.3% 时，一个月内赚到 20% 的概率是 35%；风险 2.5% 时是 8%。
- **没有每日亏损上限，就没有这个分界点。** 一个月内赚到 20% 的概率，风险 2% 时是 40%，3% 时是 41%。
- **20% 只是举例。** 要赚多少才能获奖，比赛结束前谁也不知道。想换目标、亏损上限或天数，可以改 [`contest.json`](contest.json)。
<!-- contest:end -->

这是模拟结果，不是对单笔风险的建议。

```text
python prop_firm_simulator.py --rules contest.json --risk 0.75 1 1.5 2 3
python prop_firm_simulator.py "contest, a month" --rules contest.json --trades 2 --risk 2.3 2.5
```

### 如果所有人都抛硬币？

**10 月，438 名交易者参加了一家 Prop Firm 的免费比赛，赚到 0.5% 就能排第十。如果这 438 人每笔交易都靠抛硬币决定，第十名大约要赚到 13%。**

这家公司每月用模拟账户办一场比赛，并公布前十名。单日亏损 4% 或总亏损 10% 就会出局。这里的抛硬币是指：胜率 50%，盈亏比 1，每天 3 笔，单笔风险 1%，成本为单笔风险的 5%，浮动亏损也算。我们按同样的规则，算了 2026 年 6 月到 11 月的全部六场比赛：

| 2026 年 | 参赛人数 | 实际第十名 | 所有人都抛硬币时的第十名 |
|---|---:|---:|---:|
| 6 月 | 414 | +21.0% | +12.7% |
| 7 月 | 351 | +9.1% | +11.6% |
| 8 月 | 476 | +1.8% | +13.8% |
| 9 月 | 392 | +1.9% | +12.7% |
| 10 月 | 438 | +0.5% | +12.7% |
| 11 月 | 551 | +5.6% | +13.8% |

最后一列是中位数。以 10 月为例，这样的比赛办十场，大约有九场的第十名在 +10.7% 到 +14.7% 之间。

- **这不代表交易者还不如抛硬币。** 参赛人数包括所有报名的人，有些人可能一笔都没做。靠抛硬币，约有三分之一的机会超过 10 月的第十名，所以大约 30 个抛硬币的账户就能达到同样的成绩。
- **冠军的成绩，抛硬币够不着。** 六场比赛的第一名赚了 44% 到 121%。按上面的设定抛硬币，1,000 次里不到 1 次能赚这么多。所以这张表并不说明冠军是靠运气。
- **单笔风险很关键。** 风险 2% 时，连亏两笔加上成本就是 4.2%，超过每日亏损上限。这时 100 个抛硬币的账户里，有 99 个在月底前就出局了。

这里不写公司名称，因为我们讲的是比赛，不是某一家公司。想核对结果，请写信到 partners@fibalgo.com，我们会把链接发给你。

`coin_contest.py` 把所有可能的输赢次数和各自的概率都算了一遍。可以换一个风险，换成自己的胜率，或者算你自己的比赛：

```text
python coin_contest.py
python coin_contest.py --risk 2
python coin_contest.py --win 45 --rr 1.5
python coin_contest.py --entered 1000 --days 10 --daily-loss 5
```

## 公司改了规则，通过率会变多少？

<!-- change:start -->
2026 年 11 月以来，12 家公司修改了 19 个考核的规则：12 个变严，7 个放宽。

**FTMO 2-Step Swing 的新规只适用于泰国和菲律宾的客户，这是 FTMO 在 2026 年 12 月 24 日告诉我们的。** 它的官方页面只写了 “selected countries”（部分国家）。在这两个国家，每日亏损上限是 3%，不再是 5%。以胜率 45%、盈亏比 1.5 的交易者为例，单笔风险 1% 时，通过率从 59% 变为 6%；0.9% 时从 62% 变为 61%；0.5% 时仍是 79%。[FTMO Swing 新规详细说明](rule-changes.zh-CN.md#ftmo-的-swing-新规适用于哪些国家)
<!-- change:end -->

**[Prop Firm 考核变难了吗？](rule-changes.zh-CN.md)** 列出了每一项变化前后的通过率，并附官方页面链接。新旧规则都在 [`rule_changes.json`](rule_changes.json) 里。

## 连亏两笔就停手

示例交易者（胜率 45%，盈亏比 1.5，每天 3 笔）通过 FTMO 1-Step 的概率：每天三笔都做，或者连亏两笔当天就停手。

<!-- stop:start -->
| 单笔风险 | 三笔都做 | 连亏两笔就停手 |
|---:|---:|---:|
| 0.9% | 63% | 63% |
| 1% | 17% | 61% |
| 1.25% | 21% | 56% |
| 1.5% | 12% | 12% |
<!-- stop:end -->

加上成本，三笔全亏在风险 0.9% 时是 2.84%，仍在 3% 的每日亏损上限之内；风险 1% 时是 3.15%。风险 1.5% 时，亏两笔就已经超限。

```text
python prop_firm_simulator.py "ftmo 1" --risk 0.9 1 1.25 1.5 --stop-after 2
```

## 哪些算进去了，哪些没有

- **通过率由你输入的数字决定，不是承诺。** 胜率本身只是估计，真实交易也可能连赢或连亏。这里每笔交易都独立随机，单笔风险始终不变。
- **除了标 \* 的三个考核，只按已平仓的盈亏计算。** 公司还会计入浮动亏损，所以实际通过率更低。加上 `--open-losses`，所有考核都会计入浮动亏损：风险 1% 时，上面大多数通过率会下降 1 到 4 个百分点。Earn2Trade 有 2.2% 每日亏损上限的那四行，通过率只剩一半左右：两笔止损加上成本就已经亏了 2.1%，第三笔只要稍有浮亏，考核就会失败。
- **计入浮动亏损时，每笔交易都是一次随机游走：** 从入场价出发，先触及止损或止盈，就在该价位平仓。真实价格并不总是这样走，所以请把这个差距看作估算。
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
| `trailing` | `"day"`：回撤线跟随每日收盘后的最高余额；`"trade"`：跟随每笔交易后的最高余额；`"open"`：跟随账户的最高净值，浮动盈利也算，同时计入浮动亏损。回撤线固定不动时不写 |
| `stops_at` | 移动的回撤线升到这里为止：`0` 是初始余额，`0.2` 是初始余额以上 0.2% |
| `daily_loss` | 单日亏损达到这个数，考核结束。如果按当日开盘余额计算，加上 `"daily_from": "opening"` |
| `daily_pause` | `true`：触及 `daily_loss` 后只暂停当天交易，触及上限的那一笔按全部亏损计算；`"once"`：第二次触及时考核结束。没有写 `daily_loss` 时，`true` 只会在上面的表格里加上 † 标记 |
| `daily_profit` | 单日盈利最多有这么多计入盈利目标 |
| `trade_loss` | 单笔亏损达到这个数，考核结束（占该笔交易前余额的百分比） |
| `best_day` | 最佳单日盈利最多占总盈利的百分比（一致性规则）。如果按全部盈利日的盈利总和计算，不扣除亏损日，加上 `"best_day_of": "winning_days"` |
| `min_days`、`profitable_days`、`max_days` | 每个阶段的最少交易日、最少盈利日、最多交易日 |
| `open_losses` | `true`：同时计入浮动亏损，与 `--open-losses` 相同 |

**发现规则过期了？** 请[提交 issue](https://github.com/FibAlgo/prop-firm-simulator/issues/new)，附上官方页面链接，中文也可以。公司经常改规则，付款前请自己再看一遍官方页面。

## 结果可信吗？

- 不计成本时，抛硬币式的交易先到 +10% 还是先到 −10% 的概率各为一半；先到 +5% 而不是 −10% 的概率是三分之二。脚本算出来的结果与此一致。
- 浮动盈利也抬高回撤线时，同样有理论值可以对照：不计成本，抛硬币式的随机交易在从最高点回撤 5% 之前先盈利 6% 的概率是 30%。脚本算出来也是 30%。
- **另一个模拟也得到了相近的结果。** [TradingLookup](https://tradinglookup.com/prop-firms/pass-probability-study/)（CC BY 4.0）公布了四个交易者在 148 个考核中的模拟通过率。我们用它文件里的规则重新模拟了这四个交易者，只按已平仓的盈亏计算：592 个通过率里，有 565 个与它相差不超过 2 个百分点。它在限制较紧的考核里会降低风险，具体做法是我们推测的；不作这个推测，则是 545 个。这只验证了计算方法，没有核实考核规则。
- 随机数是固定的，所以同样的输入每次结果都相同。我们选用的是抛硬币结果正好准确的一组；换一组随机数（脚本里的 `SEED`），通过率可能高或低约 1 个百分点。
- 同样的规则也在[我们的网页版](https://fibalgo.com/tools/prop-firm-simulator?utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme-zh)（英文）上运行，用另一种编程语言写成。两边使用同一组随机数：2026 年 12 月 24 日核对时，44 个考核的通过次数完全相同。
- 运行测试：`python -m unittest`。每次修改后，GitHub 会自动运行测试并重新生成上面的表格。

[MIT 许可证](LICENSE)。这些公司没有参与本项目，名称归各公司所有。仅供学习，不构成投资建议。

注册[免费的 FibAlgo 账户](https://fibalgo.com/zh/signup?plan=basic&utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme-zh-signup)，即可使用 [35 个免费的 TradingView 指标](https://fibalgo.com/zh/library?utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme-zh)（订单块、公允价值缺口、流动性、威科夫）。
