# 地面传球 · Low Pass

地面传球影响运动战短传和地面直塞的方向误差，以及辅助传球的计划到达速度。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/lp/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 准确性输入 **60、90** | 收益拐点 | 40–59、60–89、90–120 每点约增加 0.5、2.7、1.1 分内部精度。 | [What a point buys](https://efootballexplained.com/stats/lp/) · [Passing and Finishing](https://efhub.com/articles/261019_3-passing-and-finishing-the-threshold-is-90-for-both) |
| 卡值或比赛值 ≥ **70** | 解锁判定 | 解除外脚背地传弧线动作的属性限制。两者都低于 70 时只保留两种弧线版本。外脚背弧线球技能不能绕过此条件，传球方向仍须合适。 | [The maths](https://efootballexplained.com/stats/lp/) · [Outside Curler · Which stats it reads](https://efootballexplained.com/skills/outside-curler/) |
| 卡值 ≥ **85** | 解锁判定 | 地传或地面直塞偏离朝向 60°–157° 且该方向有队友，可选特殊传球动作。技能与增能不计。 | [The maths](https://efootballexplained.com/stats/lp/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 地传 **60、70、80、90、99** | 样本 | 惯用脚静止无压迫，非一脚出球，70 km/h 典型地传平均偏差依次 3.00°、1.93°、1.08°、0.68°、0.59°。 | [In numbers](https://efootballexplained.com/stats/lp/) |
| 辅助传球 **40、80、90、99、120** | 样本 | 计划到达速度倍率为 0.825、0.94、0.98、1、1.04。全手动改由力量条决定。定位球短传只取计划速度。 | [The maths](https://efootballexplained.com/stats/lp/) |
| 逆足普通传球 | 交互 | 珠海列出的四档扣值为 15、11、7、3。大力传球为 25、17、10、3。逆向页给出的全范围最低扣 1，适用动作待区分。 | [Weak Foot Accuracy · penalty table](https://efhub.com/articles/261019_1-weak-foot-effects-fully-revealed) · [The maths](https://efootballexplained.com/stats/lp/) |

[属性索引](README.md)
