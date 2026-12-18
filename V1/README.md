# 商品期货研究 A 组

公开版提供完整计算代码和字段模板。自行准备输入数据后方可重新运行。请先阅读 [数据说明](../DATA.md)。

## 数据与核查


1. **data/usda.csv** 取自 [USDA 每周作物进展报告](https://esmis.nal.usda.gov/publication/crop-progress)。2019–2025 年提取 130 份含 Soybean Condition 表的报告，按实际发布日期 release 对齐。每期 18 州，url 指向当期文本。good、excellent 为各州大豆优良等级占比，后缀 _18 为官方 18 州汇总。very_short 与 short 为表土水分严重不足、不足的比例。原表用短横线表示零。未对缺失报告插值。
2. **data/shfe.csv** 取自[上期所周报](https://www.shfe.com.cn/reports/tradedata/dailyandweeklydata/?query_params=weeklystock)。归档示例见 [2025 年 6 月 6 日](https://www.shfe.com.cn/data/tradedata/future/weeklydata/20250606weeklystock.dat)，替换 8 位日期可核对其它周五。筛选 o_cursor 下铜的总计行，单位吨。库存与仓单对应 SPOTWGHTS 和 WRTWGHTS，prev_ 字段取表内上期数。report 是报告日期，update 为归档更新时间。数据自 2017 年开始，研究截取至 2025 年 10 月，期内 426 份。缺席周五不填补。
3. **data/M.csv 与 data/CU.csv** 为新浪财经分月日线截取。可在[日线接口示例](https://stock2.finance.sina.com.cn/futures/api/json.php/InnerFuturesNewService.getDailyKLine?symbol=CU2506)中替换合约代码。字段为交易日期、合约、收盘价（元/吨）和成交量（手）。M 为各年 5–10 月当年 9 月和次年 1 月合约，CU 为 2019 年起能取得的分月合约。各策略以行情日期并集为交易日历，代码检查持有期每条腿的收盘价和成交量。固定样本不自动更新，不含逐笔盘口。

## 口径

两份研究均使用 2022 年初至 2025 年 10 月底的历史留出段，按总名义金额测算，固定 3 个交易日。豆粕在生长季外保持空仓，沪铜按两腿名义金额之和分配资金。费用和滑点是研究设定。实际保证金占用、整手约束、涨跌停与双腿成交风险未模拟。结论限于该样本和规则。
