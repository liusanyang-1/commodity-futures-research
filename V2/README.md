# 商品期货研究 A 组 · V2


公开版提供完整计算代码和字段模板。自行准备输入数据后方可重新运行。请先阅读 [数据说明](../DATA.md)。

## 数据与核查


| 文件 | 字段与来源 |
|---|---|
| usda.csv | [USDA 作物进度周报](https://esmis.nal.usda.gov/publication/crop-progress)。release 取美国发布日期，good_18、excellent_18 和 bloom 分别为 18 州汇总的良好、优秀与开花比例。short、very_short 为各州表土缺水比例。原报中的短横表示零。每期有原文链接。 |
| area.csv | [USDA Acreage](https://esmis.nal.usda.gov/publication/acreage) 各年 6 月报告。k_acres 为该年大豆播种面积估计，千英亩。建模滞后一年使用。 |
| stations.csv、weather.csv | [NOAA GHCN-Daily 数据说明](https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt)。每州选择一个连续观测站，保留 2010–2026 年 4 至 10 月。原始 dly 记录按日期提取，去除 −9999 和质量标记非空的值，原值除以 10。PRCP 单位毫米，TMAX 单位摄氏度。站点表内附原始文件网址。 |
| shfe.csv | [上期所库存周报](https://www.shfe.com.cn/reports/tradedata/dailyandweeklydata/?query_params=weeklystock)。铜总计行的库存 inventory 与仓单 warrants 单位为吨。prev 为本表上期数。DAT 剔除归档时间跨日的交易信号。HTML 新格式不提供同一时间戳，按周报日可见假设处理。逐期链接在表内。 |
| nbs.csv | [国家统计局发布页](https://www.stats.gov.cn/sj/zxfb/)。从流通领域重要生产资料市场价格变动情况提取电解铜（1#）旬均价，元/吨。start 和 end 为旬起止日，released 取正文公布日。缺报不插值。 |
| M.csv、CU.csv | [新浪财经分月行情示例](https://stock2.finance.sina.com.cn/futures/api/json.php/InnerFuturesNewService.getDailyKLine?symbol=CU2612)。将 symbol 换成对应合约。交易日 date、合约 contract、收盘价 close（元/吨）、成交量 volume（手）。豆粕截取每年 5 至 10 月的当年 9 月和次年 1 月合约。 |

所有数据是固定快照，截止 2026-10-31。归档可能修订。气象和行情不保证是首发版本。所有收益是历史模拟，未计入整手、涨跌停、资金成本及保证金约束。

## 结果文件

- forecasts 表保存模型输入与预测。M 的目标为优良率变化（百分点），交易方向来自预测减实际。CU 的 y 为组合毛收益（基点），budget 为按报告日价格估算的往返成本。
- trades 表的 gross、cost、net 为小数，0.01 表示 1%。side 为正代表豆粕做多或铜买近卖远。
- summary 和 stress 表内带百分号的字段以百分数表示。空仓期净收益为零，零交易不计算胜率。
- M_switches、M_threshold、CU_filter、CU_subsets 记录事后复盘。运行前约定在 protocol.md。
