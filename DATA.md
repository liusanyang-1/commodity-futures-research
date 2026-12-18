# 数据口径及来源

本仓库提供输入字段模板、原始样本 SHA-256 和源站入口。模板只含列名，未提供可直接交易的行情数据。自行补足数据时，请按列名存为不带 .schema 的同名 CSV。保持日期升序、价格及数量单位不变。不同快照或后续修订可能导致结果变化。

详见 [V1 口径](V1/README.md) 和 [V2 口径](V2/README.md)。V3 复用 V2 数据。V2 中两项 V1 回归核对的断言用于固定样本，替换样本时应重新设定核对值。

| 文件 | 行数 | SHA-256 |
|---|---:|---|
| V1/CU.csv | 19498 | d71c88edd3e3ca52e94f21205c18ea5309eec9f141e842c95bc363eb696343ad |
| V1/M.csv | 1494 | dd42a5f7aa7b1ccc608735c9bbd445591451f7f3d2621964633c11972c5d3964 |
| V1/shfe.csv | 428 | 49f49692a0c7a705d377273ff4f1eeefae472b54e531e432732eb7bbdba5274d |
| V1/usda.csv | 2340 | e997d0ca1dfc2393ac34ab39c137144a410d7334395b6cb7c196fea489817ad1 |
| V2/area.csv | 144 | d5ba66e5a119bb2224753f4ea7ea7a94283c73fe48ce2a17f367b613462b4dc6 |
| V2/CU.csv | 21897 | 432417c7a7bbf1eb52dba6d2270072165f948973e10049b44003d97f97dcc451 |
| V2/M.csv | 1708 | f5ab95e65b2961da28d7f0a5535caff0efa3d3b8c7c73e2936589327f4d42be3 |
| V2/nbs.csv | 167 | e48a9c5d4413176879e0863d3326d38a4ed6398e44eddd0304c3be419e3d327f |
| V2/shfe.csv | 472 | f8264544ec4a98f4409d37c7e58b8cb4a5fce17a762272615f4917a0d36c6be6 |
| V2/stations.csv | 18 | ae183022b761c5d2bf4338ce7190ad89c4dc3a2c03bb7f4707757f416990c14b |
| V2/usda.csv | 2700 | 67118cc4ec5393ed3842609991ecf9b0520b6bad3b001cf26616f24016af920d |
| V2/weather.csv | 65482 | f8b89dfb31769cc7afe672d1ed05796e90230498fd88d37c34d75cab153422ee |
| V3/area.csv | 144 | d5ba66e5a119bb2224753f4ea7ea7a94283c73fe48ce2a17f367b613462b4dc6 |
| V3/CU.csv | 21897 | 432417c7a7bbf1eb52dba6d2270072165f948973e10049b44003d97f97dcc451 |
| V3/M.csv | 1708 | f5ab95e65b2961da28d7f0a5535caff0efa3d3b8c7c73e2936589327f4d42be3 |
| V3/nbs.csv | 167 | e48a9c5d4413176879e0863d3326d38a4ed6398e44eddd0304c3be419e3d327f |
| V3/shfe.csv | 472 | f8264544ec4a98f4409d37c7e58b8cb4a5fce17a762272615f4917a0d36c6be6 |
| V3/stations.csv | 18 | ae183022b761c5d2bf4338ce7190ad89c4dc3a2c03bb7f4707757f416990c14b |
| V3/usda.csv | 2700 | 67118cc4ec5393ed3842609991ecf9b0520b6bad3b001cf26616f24016af920d |
| V3/weather.csv | 65482 | f8b89dfb31769cc7afe672d1ed05796e90230498fd88d37c34d75cab153422ee |