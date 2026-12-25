# 空中传球 · Lofted Pass

空中传球影响长传、传中和解围的精度，也影响弧线最高点、AI 传中选择和队友前插距离。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/lop/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 准确性输入 **60、90** | 收益拐点 | 三个区间每点增加的内部精度约为 0.5、2.7、1.1 分。 | [What a point buys](https://efootballexplained.com/stats/lop/) · [Passing and Finishing](https://efhub.com/articles/261019_3-passing-and-finishing-the-threshold-is-90-for-both) |
| 卡值 ≥ **85** | 解锁判定 | 解锁两类动作。长传超过 24 米且向前偏角不超过 25°，或向侧后方 60°–157° 传球且该方向有队友。技能与增能不计。 | [The maths](https://efootballexplained.com/stats/lop/) |
| AI 空传输入 ≥ **90** | 收益上限 | 传中基础概率从 60 及以下的 10% 升至 60%。转移球倾向在 70–90 增长。两者到 90 停止增加。 | [The maths](https://efootballexplained.com/stats/lop/) |
| 持球人卡值含精准长传修正 ≥ **95** | 收益上限 | 75–95 让队友主要前插可触发距离最多扩大 18 米。精准长传在此加 10。 | [The maths](https://efootballexplained.com/stats/lop/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 空传 **60、80、85、90、99** | 样本 | 惯用脚静止无压迫，80 km/h 常用长传动作的平均偏差为 4.94°、2.31°、1.84°、1.50°、1.31°。 | [In numbers](https://efootballexplained.com/stats/lop/) |
| 空传含技能 **40、99、120** | 样本 | 计划最高点约 7.5、5.5、5.0 米，再按距离和角度调整 −2 至 +1.8 米。精度技能只取最高加成。 | [The maths](https://efootballexplained.com/stats/lop/) |

**待查**　传球距离和角度如何共同修正最高点？

[属性索引](README.md)
