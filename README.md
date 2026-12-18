# 商品期货量化研究

两条研究线，三轮历史实验。每个版本保留一份豆粕研究和一份沪铜研究，包含模型解释、可执行 Python、回测与局限。可直接在 GitHub 中打开 Notebook 查看保留的聚合结果。

| 版本 | 豆粕择时 | 沪铜跨期 | 研究设计 |
|---|---|---|---|
| V1 | [优良率预期差](V1/01_soybean_meal.ipynb) | [库存季节门槛](V1/02_copper_spread.ipynb) | [基线说明](V1/README.md) |
| V2 | [气象与开花阶段](V2/01_weather_v2.ipynb) | [库存、期限结构与基差](V2/02_inventory_v2.ipynb) | [实验约定](V2/protocol.md) |
| V3 | [报告前后价格反应](V3/01_meal_event.ipynb) | [曲线条件偏离](V3/02_copper_pricing.ipynb) | [实验约定](V3/protocol.md) |

[三版比较与归因](REPORT.md) · [第二轮研究日志](V2/研究日志.md) · [第三轮结果表](V3/results) · [数据说明](DATA.md)

## 阅读和复现

每个版本都有独立目录。公开仓库保留六份 Notebook 的全部计算代码、方法说明、净值图和聚合结果。原始行情、库存及其他输入快照和明细输出没有公开打包。无数据也可阅读已保存的图表。重新运行前须自行准备合规数据，列名模板见各版 data 目录。

使用 Python 3.13。从仓库根目录执行以下命令，进入 JupyterLab 后从具体版本目录打开 Notebook。

~~~bash
python -m pip install -r V3/requirements.txt
python check_data.py V3
python -m jupyter lab
~~~

第二轮用 2026 年作为新增历史检验期。第三轮已知第二轮结果，第三轮的同一时期属于探索性复盘。不同版本的原始窗口不同，请按第三轮列出的共同报告日比较。所有结果均为历史模拟，不能当作未来收益承诺。


