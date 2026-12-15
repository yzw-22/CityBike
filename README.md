# 城市的呼吸：纽约共享单车的24小时出行图谱

本项目分析纽约 Citi Bike 2026 年 9 月的出行记录，比较工作日与周末的小时节律、站点借还方向，以及会员与非会员的出行分布。发现与数据口径见[分析摘要](outputs/findings.md)和[数据说明](outputs/data_summary.md)，图表设计见[视觉说明](docs/visual_design.md)。

![工作日核心区借还总量与全域出发曲线](outputs/figures/hero.png)

## 查看项目

在浏览器中打开根目录的 `index.html` 可离线浏览交互图表。静态图表位于 `outputs/figures/`；课件、讲稿和演示说明位于 `presentation/`；实验报告位于 `report/`。

## 重绘图表

项目附有处理后的汇总数据，可用 Python 3.12 和 `requirements.txt` 中的依赖重绘静态图与网页：

```sh
python3 -m pip install -r requirements.txt
python src/visualize.py
python src/app.py
```

如需从原始行程重算，请从 [Citi Bike System Data](https://citibikenyc.com/system-data) 下载 2026 年 9 月数据，解压到根目录的 `202609-citibike-tripdata/` 后运行 `sh build.sh`。原始出发时间和结束时间按纽约当地钟表时间处理；9 月末跨月出发可能不完整。全域统计包含少量新泽西事件，静态地图只显示核心区域。

## 数据与来源

- [Citi Bike 数据条款](https://citibikenyc.com/data-sharing-policy)：项目仅用于课程分析，不重新发布原始行程明细。项目与运营方无隶属关系。
- [NYC Department of City Planning 行政区边界](https://data.cityofnewyork.us/d/gthc-hcne)：经简化后用于离线地图。相关使用条款见 [NYC Open Data](https://opendata.cityofnewyork.us/overview/#termsofuse)。
- 参考研究与完整数据口径见 [实验报告](report/main.tex)。
