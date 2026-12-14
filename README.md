# 城市的呼吸——纽约共享单车的24小时出行图谱

The Pulse of New York: A 24-Hour Visualization of Urban Bike Mobility

数据可视化课程 Option 2。2026 年 9 月工作日两峰，同一座最繁忙的站点从净流入转为净流出。详见 [发现](outputs/findings.md)、[数据审计](outputs/data_summary.md) 和 [视觉设计](docs/visual_design.md)。

![工作日核心区借还总量与全域出发曲线](outputs/figures/hero.png)

## 离线演示

保留目录结构直接打开 index.html，无服务器、网络或数据库依赖。数据与底图内嵌，静态图从 outputs/figures 加载。课件见 presentation/CityBike.pptx，讲稿与操作问答见同目录 talk.md、demo.md。全域含少量新泽西事件，核心区地图仅截取部分站点。时间为无时区字段按纽约当地钟表时间解读，月末出发可能不全。

## 从根目录复现

使用 Python 3.12，推荐在虚拟环境执行。随附聚合可直接重绘。全量重算先从 [Citi Bike System Data](https://citibikenyc.com/system-data) 下载 202609-citibike-tripdata，解压到同名目录，保留 _1.csv 到 _5.csv，勿把 JC 独立文件混入。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
sh build.sh
```

build.sh 存在原始目录时运行 DuckDB 预处理（含 OD 双向核对），否则使用 data/processed/pulse.json。该文件 stations 为站号、名称、经纬度和一致性统计，hour 为星期、小时、用户组、次数，events 为日型、小时、站号、借、还，od 为日型、小时、起、终、次数、异站总数。日型 0 工作日，1 周末。types 和 cdf 分别记录车型统计及分钟分箱。tests/check.py 核对本月结果。可选安装 playwright 后运行 python tests/ui.py，需本机 Chrome。

报告需要 TeX Live（XeLaTeX、ctex、Fandol）。在 report 下填写 main.tex 的身份项和 AI 声明，运行两次以下命令并将 Your Name 换为本人姓名。
```sh
xelatex -jobname="Your Name-report" main.tex
```
课件为可直接使用的初稿，图表采用高清静态图。可选构建脚本 src/deck.mjs 依赖 Codex 桌面运行时和 Presentations 技能，普通重绘不依赖它。设 RUNTIME 为运行时 dependencies 目录，SKILL_DIR 为技能目录，RUNTIME_NODE_MODULES 为运行时 node/node_modules；在根目录建立 .build，链接该 node_modules 到 .build/node_modules，复制脚本到 .build 并以运行时 Node 执行 .build/deck.mjs，输出文件须尚不存在。python src/package.py 生成同名根文件夹附件，报告 PDF 单交。

## 来源与使用范围

- [Citi Bike 数据条款](https://citibikenyc.com/data-sharing-policy)。仅提供非商业课程分析及其配套汇总，不重新发布原始明细。项目与运营方无隶属关系。
- [NYC Department of City Planning, Borough Boundaries](https://data.cityofnewyork.us/d/gthc-hcne) 经简化用于离线地图。可从该页导出 GeoJSON，运行 python src/coast.py 文件路径 更新 data/coast.json。[NYC Open Data 使用条款](https://opendata.cityofnewyork.us/overview/#termsofuse)。
- 用户提供主题和核心设计，ChatGPT（Codex）辅助细化分析、编程、可视化、测试、报告及课件初稿。参考研究见 report/main.tex。
