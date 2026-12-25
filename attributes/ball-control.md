# 控球 · Ball Control

决定接球时能否把球停稳、第一脚把球推多远，也影响假动作触球。普通带球不读控球。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/bc/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 控球 **60、90** | 收益拐点 | 重停球每点减少的额外球速，40–59 约 0.14、60–89 约 0.20、90–99 约 0.21 km/h。 | [What a point buys](https://efootballexplained.com/stats/bc/) |
| 卡片自身控球 ≥ **79、84** | 解锁判定 | 分别开放部分停球或技巧动作，具体动作未识别。状态、技能加成和增能不计。 | [The maths](https://efootballexplained.com/stats/bc/) |
| 持有马赛回旋，卡片自身控球 ≥ **85** | 解锁判定 | 接球时多一种特殊第一脚触球动画。增能和技能数值加成不计。这个条件只限制额外接球动作。 | [The maths](https://efootballexplained.com/stats/bc/) · [Marseille Turn · The maths](https://efootballexplained.com/skills/marseille-turn/) |
| 控球达到 **78、95、111** | 离散变化 | 长停球动作后分别再等 2、1、0 个更新周期，每周期约 37 ms。 | [What a point buys](https://efootballexplained.com/stats/bc/) · [In numbers](https://efootballexplained.com/stats/bc/) |
| 控球 ≥ **99** | 收益上限 | 重停球额外推球速度归零。仍有方向误差，地面约 ±5°，空中约 ±10°。 | [How it works](https://efootballexplained.com/stats/bc/) · [The maths](https://efootballexplained.com/stats/bc/) |
| Visionary Pass 生效时 **99** | 收益上限 | 接球输入加 6，最多加至 99。 | [The maths](https://efootballexplained.com/stats/bc/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 控球 **40、99** | 样本 | 队友地滚球的干净停球速度界线从 70 升到 80 km/h，高球从 50 升到 60。反应时间也参与判定。 | [The maths](https://efootballexplained.com/stats/bc/) · [How it works](https://efootballexplained.com/stats/bc/) |
| 对手最后触球 | 交互 | 控球决定能否停稳，地滚球界线为 50–60 km/h。抢断决定第一脚把球推出多远。 | [The maths](https://efootballexplained.com/stats/bc/) |
| 球速 km/h > **36** | 场景条件 | 假动作触球可能切换处理方式。垂直速度绝对值超过 7.5 km/h 时必切换。技能持有者的触球时间窗按控球 +20 计算。时间窗约 1–3 周期，随控球拓宽至 100。 | [The maths](https://efootballexplained.com/stats/bc/) |
| 逆足精度 1 至 4 档 | 来源分歧 | 逆向页给出扣 20、13、6、0 点。珠海的停球表为 7、4、2、0，前一组在其表中对应盘球。两组分开保留。 | [The maths](https://efootballexplained.com/stats/bc/) · [Weak Foot Accuracy · penalty table](https://efhub.com/articles/261019_1-weak-foot-effects-fully-revealed) |
| 控球 **60、80、90、99** | 样本 | 相对地面来球 60 km/h、球员跑速 20 km/h，第一脚平均额外球速为 8、4、1.9、0 km/h。 | [In numbers](https://efootballexplained.com/stats/bc/) |

[属性索引](README.md)
