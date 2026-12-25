# 加速 · Acceleration

加速决定起跑到极速所需时间，也略微影响急停和转身动画。部分 AI 跑动会先和意识属性取平均。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/accel/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 加速 **60、90** | 收益拐点 | 速度固定 80，40–59、60–89、90–120 每点将达速时间约缩短 7、30、9 ms。 | [What a point buys](https://efootballexplained.com/stats/accel/) · [In numbers](https://efootballexplained.com/stats/accel/) |
| 加速与紧密控球均值 ≥ **99** | 收益上限 | 部分带球触球动画的加速收益到此停止。 | [The maths](https://efootballexplained.com/stats/accel/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 实际跑速 km/h **15、22.5** | 场景条件 | 先快速起步，再中速加速，最后缓慢接近极速。加速 40 到 99，第一段推力约增 34%，后两段约增 53%。 | [How it works](https://efootballexplained.com/stats/accel/) |
| 速度 80，加速 **60、80、90、99、120** | 样本 | 静止到极速约需 3.20、2.56、2.31、2.22、2.04 秒。 | [In numbers](https://efootballexplained.com/stats/accel/) |
| 特定无球跑动 | 交互 | 门将取加速和门将意识的均值，指定对位或盯人取防守意识，部分进攻跑位取进攻意识。 | [The maths](https://efootballexplained.com/stats/accel/) · [Match-up and man marking](https://efhub.com/articles/261207_8-the-mechanic-that-overhauls-defender-builds) |
| 特定带球状态低于 km/h **20** | 场景条件 | Acceleration Burst 增强 2.5% 带球加速度。触球规划和跑动主路径分别计算。 | [The maths](https://efootballexplained.com/stats/accel/) |

**待查**　手控球员何时进入系统指派的加速分支？三段推力系数待核。

[属性索引](README.md)
