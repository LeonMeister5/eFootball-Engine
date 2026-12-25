# 国际服版本对照

核对日为 2026-12-25。逆向页标注 Android 11.1.1，保留构建号。公开版本号和客户端构建号单独记录。

| 更新 | 研究影响 | 出处 |
|---|---|---|
| 2026-10-15 · 6.1.1 | 记录比赛版本时间锚点。 | [公告](https://www.konami.com/efootball/en/topic/news/5962) |
| 2026-12-03 · 6.2.0 | 近射扑救速度、单刀预判和反应调整。旧版近射计时须重测。 | [移动端公告 · Gameplay](https://www.konami.com/efootball/en/topic/news/6189) |
| 6.2 · 封堵 | 珠海报告覆盖加成减半，限定张开身体封堵。远射另有提前侧移，约 0.5 米。 | [封堵 §1](https://efhub.com/articles/261205_5-big-nerf-99-gk-reach-now-plays-like-72) · [远射对照](https://efhub.com/articles/261209_5-have-long-shots-finally-been-nerfed) |
| 6.2 · 传射 | 作者检查地传、长传、传中、直塞配置，以及射门和头球动作模块，未报告这些表的数值变化。 | [版本比对 §2–3](https://efhub.com/articles/261205_5-big-nerf-99-gk-reach-now-plays-like-72) |
| 6.2 · 盘带 | 作者比对盘带动画及匹配表，仅报告新增高频盘带技能的激活逻辑。停球、体力和跑动函数不在该对照范围。 | [版本比对 §4](https://efhub.com/articles/261205_5-big-nerf-99-gk-reach-now-plays-like-72) |
| 2026-12-17 · 6.2.1 | 珠海报告对比的引擎参数与 6.2 一致。未披露逐函数清单。 | [公告](https://www.konami.com/efootball/en/topic/news/6246) · [参数比对 §5](https://efhub.com/articles/261218_3-everything-new-in-efootball-v6-2-1) |

其余机制保留原构建标签。6.2.1 对 6.2 的比对无法补齐 6.2 以前的证据缺口。

## 更新流程

1. 核对平台、日期、游戏版本和构建号，列出中间各次大更。公告定位改动方向。
2. 比对新旧逆向报告的具体分支、参数或控制变量实验。区分表数据与运行逻辑。
3. 更改 data 中受影响记录，保留来源、旧值、分歧及未覆盖范围。更新本页和进度。
4. 重新生成文档，运行检查和样本测试，提交后核对远端。优化器接入后补做固定卡片回归。
