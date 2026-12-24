# Prop Firm 考核变难了吗？

[English](rule-changes.md) · **简体中文** · [模拟器](README.zh-CN.md)

<!-- lead:start -->
**没有全面变难。2026 年 11 月以来，12 家公司修改了 19 个考核的规则：12 个变严，7 个放宽。单笔风险 0.5% 的交易者，19 项变化里有 6 项对通过率的影响不到 1 个百分点。** 风险 1% 时，只有 4 项是这样。

<img src="rule-changes-zh.svg" width="900" alt="19 项规则变化：同一个交易者在单笔风险 1% 和 0.5% 时，变化前后的通过率">
<!-- lead:end -->

## 差别从哪里来

<!-- reasons:start -->
- **每日亏损上限：风险 1% 时影响很大，0.5% 时几乎没有影响。** 加上成本，一天三笔全亏，风险 1% 时亏 3.15%，0.9% 时亏 2.84%，0.5% 时亏 1.58%。FTMO 把[泰国和菲律宾](#ftmo-的-swing-新规适用于哪些国家)客户 Swing 账户的每日亏损上限从 5% 降到 3%，同时提高了第二阶段目标：通过率在风险 1% 时从 59% 变为 6%，0.9% 时从 62% 变为 61%，0.5% 时仍是 79%。标准版 2-Step 的规则没有变。
- **最大亏损：风险 0.5% 时同样有影响。** Take Profit Trader 把 &#36;25K Classic 的最大亏损减少了 &#36;500：风险 1% 时从 48% 变为 36%，0.5% 时从 64% 变为 47%。HyroTrader One-Step 则从 6% 放宽到 8%：风险 1% 时从 57% 变为 66%，0.5% 时从 73% 变为 81%。
- **期限：风险越小，影响越大。** Earn2Trade 的 60 天期限让通过率在风险 1% 时下降 2 个百分点，0.5% 时下降 4 个，0.3% 时下降 25 个。
<!-- reasons:end -->

## FTMO 的 Swing 新规适用于哪些国家？

<!-- swing:start -->
**泰国和菲律宾。这是 FTMO 在 2026 年 12 月 24 日告诉我们的。** [它的官方页面](https://ftmo.com/en/trading-objectives/#2-step-max-daily-loss)只写了 “selected countries”（部分国家）。

- **那里的规则有什么不同？** 2026 年 12 月 17 日起购买的 2-Step Swing 账户，每日亏损上限是 3%，不再是 5%，通过考核后拿到的 FTMO 账户也一样。第二阶段（Verification）的目标从 5% 升到 6%。
- **通过率变了多少？** 以胜率 45%、盈亏比 1.5、每天 3 笔、成本为单笔风险 5% 的交易者为例：单笔风险 1% 时，通过率从 59% 变为 6%；0.9% 时从 62% 变为 61%；0.5% 时仍是 79%。加上成本，一天三笔全亏，风险 1% 时亏 3.15%，超过新上限；0.9% 时亏 2.84%，还在上限之内。
- **其他国家的 Swing 账户仍是旧规则。** 标准版 2-Step 在所有国家都没有变。名单以后可能会变，付款前请看订单页面，上面会显示你适用的规则。
<!-- swing:end -->

## 每一项变化，之前和现在

<!-- table:start -->
| 生效日期 | 变化 | 风险&nbsp;1% | 风险&nbsp;0.5% |
|---|---|---:|---:|
| | **规则变严** | | |
| 2026‑12‑17 | **FTMO 2-Step Swing**：每日亏损上限从 5% 降到 3%，第二阶段目标从 5% 升到 6%。只适用于泰国和菲律宾的客户，这是 FTMO 在 2026 年 12 月 24 日告诉我们的，官方页面只写了 “selected countries”（部分国家） ([来源](https://ftmo.com/en/trading-objectives/#2-step-max-daily-loss)) | 59%&nbsp;→&nbsp;6% | 79%&nbsp;→&nbsp;79% |
| 2026‑12‑13 | **Next Level Funded 2-Step Flex**：最大亏损从 8% 降到 6%，每日亏损上限从 4% 降到 3%\* ([之前](https://web.archive.org/web/20261207042358/https://www.nextlevelfunded.com/faqs), [现在](https://www.nextlevelfunded.com/faqs)) | 52%&nbsp;→&nbsp;11% | 72%&nbsp;→&nbsp;59% |
| 2026‑12‑13 | **Next Level Funded 1-Step Flex &#36;100K**：最大亏损从 6% 降到 5%，每日亏损上限从 4% 降到 2.5%\* ([之前](https://web.archive.org/web/20261207042358/https://www.nextlevelfunded.com/faqs), [现在](https://www.nextlevelfunded.com/faqs)) | 58%&nbsp;→&nbsp;17% | 73%&nbsp;→&nbsp;68% |
| 2026‑11‑23 | **Take Profit Trader &#36;25K Classic**：最大亏损从 &#36;1,500 降到 &#36;1,000 ([来源](https://takeprofittrader.com/blog/plans)) | 48%&nbsp;→&nbsp;36% | 64%&nbsp;→&nbsp;47% |
| 2026‑12‑19 | **Horizon 1-Step Classic**：不设每日亏损上限的版本，最大亏损从 6% 降到 5% ([来源](https://horizon.trade/rules#rule-changes)) | 58%&nbsp;→&nbsp;52% | 73%&nbsp;→&nbsp;68% |
| 2026‑12 | **IQ Capital Flex &#36;50K**：新增最佳单日规则：不超过总盈利的 50%，付 &#36;40 可取消 ([之前](https://web.archive.org/web/20261206111050/https://support.iqcapital.io/en/articles/18320032-new-flex-plan-challenge-funded), [现在](https://support.iqcapital.io/en/articles/18320032-new-flex-plan-challenge-funded)) | 41%&nbsp;→&nbsp;36% | 47%&nbsp;→&nbsp;47% |
| 2026‑12 | **Upcomers Phoenix Classic**：两个阶段的目标都从 4% 升到 5% ([之前](https://web.archive.org/web/20261213065302/https://help.upcomers.com/en/articles/12657643-what-are-the-differences-between-upcomers-programs), [现在](https://help.upcomers.com/en/articles/12657643-what-are-the-differences-between-upcomers-programs)) | 50%&nbsp;→&nbsp;45% | 65%&nbsp;→&nbsp;62% |
| 2026‑11‑05 | **FTMO Futures Growth &#36;100K**：最大亏损从 &#36;3,500 降到 &#36;3,000 ([来源](https://ftmo.com/en/futures/blog/trading-updates/futures-trading-update-5-nov-2026/)) | 31%&nbsp;→&nbsp;27% | 43%&nbsp;→&nbsp;38% |
| 2026‑12‑22 | **Earn2Trade &#36;50K**：Gauntlet Mini 和 Trader Career Path 增加了 60 个自然日的期限，按月付费改为一次性付费 ([来源](https://www.earn2trade.com/blog/earn2trade-one-time-payment-model/)) | 18%&nbsp;→&nbsp;16% | 44%&nbsp;→&nbsp;40% |
| 2026‑12‑15 | **PipFarm Perpetuals One-Stage**：固定型账户的最大亏损从 6% 降到 3%，更高的上限（最高 6%）现在需要加价 ([来源](https://help.pipfarm.com/en/articles/6259343-max-loss-on-the-perpetuals-one-stage-challenge)) | 11%&nbsp;→&nbsp;11% | 55%&nbsp;→&nbsp;45% |
| 2026‑12‑02 | **Atlas Funded 1-Step Pro**：原来没有每日亏损上限，现在是 4%，付费可取消 ([来源](https://help.atlasfunded.com/one-step-pro)) | 61%&nbsp;→&nbsp;61% | 75%&nbsp;→&nbsp;75% |
| 2026‑12‑02 | **Atlas Funded 2-Step Pro**：原来没有每日亏损上限，现在是 4%，付费可取消 ([来源](https://help.atlasfunded.com/two-step-pro)) | 55%&nbsp;→&nbsp;55% | 73%&nbsp;→&nbsp;73% |
| | **规则放宽** | | |
| 2026‑12‑11 | **Propr 1-Step Max &#36;50K**：3% 的每日亏损上限改为可选，不带上限的账户 &#36;872，带上限的 &#36;495 ([来源](https://www.propr.xyz/rules)) | 24%&nbsp;→&nbsp;52% | 68%&nbsp;→&nbsp;68% |
| 2026‑11‑16 | **The Trading Pit 2-Phase &#36;100K**：每日亏损上限从 4% 升到 5%，最大亏损从 8%（随最高余额上移）改为 10%（固定） ([之前](https://web.archive.org/web/20261110043218/https://www.thetradingpit.com/cfds-prop-trading), [现在](https://www.thetradingpit.com/cfds-prop-trading)) | 36%&nbsp;→&nbsp;59% | 53%&nbsp;→&nbsp;79% |
| 2026‑11‑09 | **IQ Capital Core-DLL &#36;50K**：第二次触及每日亏损上限，不再判定失败 ([来源](https://support.iqcapital.io/en/articles/16087436-core-dll-futures-challenge)) | 33%&nbsp;→&nbsp;42% | 47%&nbsp;→&nbsp;47% |
| 2026‑11‑05 | **HyroTrader One-Step**：最大亏损从 6% 升到 8% ([之前](https://www.hyrotrader.com/faq/evaluation-process/minimum-trading-days/), [现在](https://www.hyrotrader.com/trading-rules/)) | 57%&nbsp;→&nbsp;66% | 73%&nbsp;→&nbsp;81% |
| 2026‑12‑17 | **Upcomers Horizon Classic Futures**：目标从 6% 降到 5% ([之前](https://web.archive.org/web/20261205092326/https://help.upcomers.com/en/articles/17337472-futures-1-step-horizon-complete-rules-overview), [现在](https://help.upcomers.com/en/articles/17337472-futures-1-step-horizon-complete-rules-overview)) | 33%&nbsp;→&nbsp;38% | 47%&nbsp;→&nbsp;52% |
| 2026‑12 | **Upcomers Odyssey**：两个阶段的目标都从 7% 降到 6% ([之前](https://web.archive.org/web/20261213065302/https://help.upcomers.com/en/articles/12657643-what-are-the-differences-between-upcomers-programs), [现在](https://help.upcomers.com/en/articles/12657643-what-are-the-differences-between-upcomers-programs)) | 59%&nbsp;→&nbsp;62% | 79%&nbsp;→&nbsp;81% |
| 2026‑11‑16 | **The Trading Pit 1-Phase &#36;100K**：最大亏损从 6% 升到 10% ([之前](https://web.archive.org/web/20261110043218/https://www.thetradingpit.com/cfds-prop-trading), [现在](https://www.thetradingpit.com/cfds-prop-trading)) | 17%&nbsp;→&nbsp;17% | 53%&nbsp;→&nbsp;76% |

官方页面查阅日期：2026-12-24。
<!-- table:end -->

有两家公司没有写明生效日期：12 月 13 日，Upcomers 的页面上还是 Phoenix Classic 和 Odyssey 的旧目标；IQ Capital 在 12 月 6 日到 9 日之间给 Flex 加上了最佳单日规则。Next Level Funded 的新规则适用于 12 月 12 日之后购买的账户。

\* Next Level Funded 的每日亏损上限从当日最高净值算起，浮动盈利也算在内。我们从当日开盘算起，所以风险 1% 时，变化前后的实际通过率都比表中低。单笔风险 0.5%、每天 3 笔时，两种算法都碰不到上限。

**为什么有几行没有变化？** 单笔风险 1% 时，一天三笔全亏会亏掉 3.15%，碰不到 Atlas Funded 新设的 4% 上限。The Trading Pit 1-Phase 和 PipFarm 改的是最大亏损，但风险 1% 时，大多数模拟仍然因为触及 3% 的每日亏损上限而失败，这一条没有改。

## 真实通过率里看得出来吗？

我们找到一个例子。2025 年 1 月 13 日，Take Profit Trader [取消了每日亏损上限](https://web.archive.org/web/20250209213441/https://takeprofittraderhelp.zendesk.com/hc/en-us/articles/24326350243613-NEWYEAR50-PROMO-FAQS)，盈利目标和最大亏损没有变。按它自己的统计，2024 年有 [16.86%](https://web.archive.org/web/20250114184404/https://takeprofittrader.com/) 的考核通过，2025 年是 [36.22%](https://web.archive.org/web/20261201101920/https://takeprofittrader.com/)。这不能证明原因就是取消了每日上限：同一天它还推出了终身五折优惠，而且我们不知道各种账户规模各卖出了多少。

## 怎么算的

- **收录哪些变化？** 2026 年 11 月和 12 月开始生效、涉及盈利目标、亏损上限、期限或最佳单日规则的变化，并且新旧规则都能在公司自己的页面或该页面的存档里查到。同一家公司同时改了几个账户规模的，表中只列一个。Horizon 还取消了标准版 1-Step Classic 的每日亏损上限，但没有写明原来是多少，所以表中只有不设每日上限的版本。IQ Capital 还从 12 月 1 日起，把带单仓亏损上限的 &#36;50K Core 账户的最大亏损从 &#36;3,000 降到 &#36;2,000（[来源](https://iqcapital-official.github.io/updates/)，德文）。公告里也提到了带每日亏损上限的 Core 账户，但它的最大亏损[在 10 月](https://web.archive.org/web/20261014042333/https://www.iqcapital.io/)就已经是 &#36;2,000。单笔风险 0.5% 时，这次下调让通过率从 64% 变为 47%。它没有列入表中，因为单笔风险 1% 再加上成本，每笔亏损都会超过这个账户 1% 的单仓上限。
- **这不是行业里的全部变化。** [PropFirmReviews](https://propfirmreviews.net/rule-changes/)（英文）每天都会列出新的变化。
- **交易者是虚构的：** 胜率 45%，盈亏比 1.5，每天 3 笔，成本为单笔风险的 5%。规则变化前后用的是同样的 10,000 组盈亏，所以差别只来自规则。
- **换成别的交易者呢？** 我们又试了五个：胜率 40%、盈亏比 2；胜率 55%、盈亏比 1；抛硬币、盈亏比 1；以及上面这位交易者每天只做 1 笔和每天做 5 笔。<!-- others:start -->风险 0.5% 时，19 项变化里有 9 到 14 项让他们的通过率变动了至少 1 个百分点；风险 1% 时有 13 到 18 项。<!-- others:end -->
- **这是模拟出来的通过率，不是真实通过率。** 这里只计算已平仓的交易。公司还会计入浮动亏损，所以实际通过率更低；风险 1% 时，Earn2Trade 的通过率大约只有表中的一半。[Funding Traders](https://fundingtraders.com/help/en/articles/18925190-what-is-changing-on-every-account) 没有列入表中也是这个原因：它的新两阶段考核 1 月 3 日推出，第一阶段目标更低（8%，原来是 10%），但浮动亏损不能超过 2%，这一条只看已平仓的交易算不出来。
- **考核更容易，不等于公司更好。** 价格、出金和公司本身都不在计算之内，我们不推荐其中任何一家。fibalgo.com 的其他页面有 FundedNext 的返佣（affiliate）链接。

## 自己算一遍

每一行的新旧规则都在 [`rule_changes.json`](rule_changes.json) 里。[下载脚本](README.zh-CN.md#运行)，换成自己的数字：

```text
python prop_firm_simulator.py --rules rule_changes.json --win 45 --rr 1.5 --risk 1 0.5
```

只看一家公司，并显示规则和各次模拟是怎么结束的：

```text
python prop_firm_simulator.py ftmo --rules rule_changes.json --details
```

发现规则写错了，或者漏了某项变化？请[提交 issue](https://github.com/FibAlgo/prop-firm-simulator/issues/new)，附上官方页面链接，中文也可以。
