# Prop Firm 考核模拟器

[English](README.md) · **简体中文**

输入胜率和单笔风险，看看你通过各家 Prop Firm（自营交易公司）考核的概率有多大：FTMO、Topstep、Apex、The5ers、FundingPips 等 12 家公司，共 44 个考核。只有一个 Python 文件，无需安装任何库。不会 Python？可以[直接在浏览器里试](https://fibalgo.com/tools/prop-firm-simulator?utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme-zh-top)，一次算一个考核。

<!-- short:start -->
- **模拟结果：每笔输赢都靠抛硬币决定，考 8 次 FTMO 2-Step，大约能过 1 次（两个阶段都过）。** 如果没有交易成本，大约 3 次能过 1 次。第一阶段要赚 10%，平均要做约 100 笔，光是成本就占账户的 5%。
- **一个平均下来能赚钱的交易者（胜率 45%，盈亏比 1.5，每天 3 笔）参加 FundingPips 1 Step Flex：单笔风险 1% 时，模拟通过率为 8%；0.5% 时为 91%。** 风险 1% 时，只要有一天头两笔都亏，加上成本就是 2.1%，超过 2% 的每日亏损上限；风险 0.5% 时，一天三笔全亏也碰不到。
- **FTMO 把部分国家 2-Step Swing 账户的每日亏损上限从 5% 降到 3%。单笔风险 1% 时，这个交易者的通过率从 59% 变为 6%；如果当天连亏两笔就停手，还有 58%。** 一天三笔全亏，加上成本是 3.15%，会直接出局。风险 0.9% 时不用停手，通过率也有 61%；1.5% 时亏两笔就已经超过上限，停手也来不及，只有 5%。[自己试试](#连亏两笔就停手) · [全部 17 项规则变化](rule-changes.zh-CN.md)

以上是模拟结果，不是真实通过率：各模拟 10,000 次，每天 3 笔，成本为单笔风险的 5%。交易者是虚构的；抛硬币为胜率 50%，盈亏比 1，单笔风险 1%。
<!-- short:end -->

<!-- picture:start -->
<img src='odds-zh.svg' width='860' alt='同一个交易者在 13 个 Prop Firm 考核中的通过率：单笔风险 1% 与 0.5%'>

**风险不是越低越好。** Bulenox 的 Option 2（&#36;50K）限时 30 天。单笔风险 0.5% 时，这个交易者常常来不及达标，通过率是 34%；单笔风险 1% 时是 48%。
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

<!-- change:start -->
2026 年 11 月以来，11 家公司修改了 17 个考核的规则：10 个变严，7 个放宽。以示例交易者为例，部分国家的 FTMO 2-Step Swing，单笔风险 1% 时通过率从 59% 变为 6%，0.5% 时仍是 79%。
<!-- change:end -->

**[Prop Firm 考核变难了吗？](rule-changes.zh-CN.md)** 列出了每一项变化前后的通过率，并附官方页面链接。新旧规则都在 [`rule_changes.json`](rule_changes.json) 里。

### 连亏两笔就停手

上面的交易者在新规则下通过 FTMO 2-Step Swing 的概率：每天三笔都做，或者连亏两笔当天就停手。

<!-- stop:start -->
| 单笔风险 | 三笔都做 | 连亏两笔就停手 |
|---:|---:|---:|
| 0.9% | 61% | 61% |
| 1% | 6% | 58% |
| 1.25% | 10% | 52% |
| 1.5% | 5% | 5% |
<!-- stop:end -->

加上成本，三笔全亏在风险 0.9% 时是 2.84%，仍在 3% 的每日亏损上限之内；风险 1% 时是 3.15%。风险 1.5% 时，亏两笔就已经超限。

```text
python prop_firm_simulator.py "swing, now" --rules rule_changes.json --risk 0.9 1 1.25 1.5 --stop-after 2
```

## 哪些算进去了，哪些没有

- **通过率由你输入的数字决定，不是承诺。** 胜率本身只是估计，真实交易也可能连赢或连亏。这里每笔交易都独立随机，单笔风险始终不变。
- **只计算已平仓的交易。** 公司还会计入浮动亏损，所以实际通过率更低；先大幅浮亏再盈利的交易影响最大。Earn2Trade 的 2.2% 每日亏损上限最明显：风险 1% 时，两笔亏损就是 2.1%，第三笔只要稍有浮亏，考核就会结束。算上浮动亏损，这四行在风险 1% 时的通过率大约只有表中的一半。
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
| `daily_pause` | `true`：触及 `daily_loss` 后只暂停当天交易；`"once"`：第二次触及时考核结束。没有写 `daily_loss` 时，`true` 只会在上面的表格里加上 † 标记 |
| `daily_profit` | 单日盈利最多有这么多计入盈利目标 |
| `trade_loss` | 单笔亏损达到这个数，考核结束（占该笔交易前余额的百分比） |
| `best_day` | 最佳单日盈利最多占总盈利的百分比（一致性规则）。如果按全部盈利日的盈利总和计算，不扣除亏损日，加上 `"best_day_of": "winning_days"` |
| `min_days`、`profitable_days`、`max_days` | 每个阶段的最少交易日、最少盈利日、最多交易日 |
| `open_profit` | 写 `true` 只会在上面的表格里加上 * 标记，不影响通过率 |

**发现规则过期了？** 请[提交 issue](https://github.com/FibAlgo/prop-firm-simulator/issues/new)，附上官方页面链接，中文也可以。公司经常改规则，付款前请自己再看一遍官方页面。

## 结果可信吗？

- 不计成本时，抛硬币式的交易先到 +10% 还是先到 −10% 的概率各为一半；先到 +5% 而不是 −10% 的概率是三分之二。脚本算出来的结果与此一致。
- 随机数是固定的，所以同样的输入每次结果都相同。我们选用的是抛硬币结果正好准确的一组；换一组随机数（脚本里的 `SEED`），通过率可能高或低约 1 个百分点。
- 同样的规则也在[我们的网页版](https://fibalgo.com/tools/prop-firm-simulator?utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme-zh)（英文）上运行，用另一种编程语言写成。两边使用同一组随机数：2026 年 12 月 24 日核对时，44 个考核的通过次数完全相同。
- 运行测试：`python -m unittest`。每次修改后，GitHub 会自动运行测试并重新生成上面的表格。

[MIT 许可证](LICENSE)。这些公司没有参与本项目，名称归各公司所有。仅供学习，不构成投资建议。

注册[免费的 FibAlgo 账户](https://fibalgo.com/zh/signup?plan=basic&utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme-zh-signup)，即可使用 [35 个免费的 TradingView 指标](https://fibalgo.com/zh/library?utm_source=github&utm_medium=referral&utm_campaign=prop-firm-simulator&utm_content=readme-zh)（订单块、公允价值缺口、流动性、威科夫）。
