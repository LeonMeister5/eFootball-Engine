# 守门员覆盖 · GK Reach

守门员覆盖影响侧扑伸展、远射最低反应时间和部分近身动作。6.2 单独削弱了封堵动作中的覆盖加成。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/gkreach/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 覆盖 ≥ **85** | 解锁判定 | 近身球多一种扑救动作。 | [The maths](https://efootballexplained.com/stats/gkreach/) |
| 覆盖达到 **50、91** | 离散变化 | 侧扑额外等待由 2 周期变为 1、0 周期。90 → 91 时侧扑评分由 87 跳到 91。 | [What a point buys](https://efootballexplained.com/stats/gkreach/) · [Goalkeeping stats](https://efhub.com/articles/261116_1-a-study-of-the-five-goalkeeping-stats) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 6.2 封堵覆盖 **90、95、99** | 样本 | 珠海报告封堵加成减半，约相当于旧版 67、70、72。仅限张开身体封堵，不能换算到侧扑。 | [§1–4 · 6.2 comparison](https://efhub.com/articles/261205_5-big-nerf-99-gk-reach-now-plays-like-72) · [v6.2 · goalkeeper positioning](https://efhub.com/articles/261209_5-have-long-shots-finally-been-nerfed) |
| 侧扑覆盖 **40、63、90、91、99、120** | 样本 | 最大伸展倍率约为 0.94、1、1.08、1.09、1.12、1.16。 | [How it works](https://efootballexplained.com/stats/gkreach/) |
| 来球距离 ≥ 米 **20** | 场景条件 | 最低反应时间改读覆盖。8–20 米混合覆盖与反应。 | [The maths](https://efootballexplained.com/stats/gkreach/) |

**待查**　6.2 封堵新旧公式图待核。侧扑与封堵的选型边界仍缺。

[属性索引](README.md)
