# 盘球 · Dribbling

盘球与速度共同决定带球极速。盘球还缩短带球规划等待，加快假动作，并参与背后抢断规避。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/drib/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 盘球 **60、90** | 收益拐点 | 速度 90 时，40–59、60–89、90–120 每点约增加 0.036、0.101、0.028 km/h。90 后仍能提速。 | [What a point buys](https://efootballexplained.com/stats/drib/) · [In numbers](https://efootballexplained.com/stats/drib/) |
| 卡片自身盘球 ≥ **80** | 解锁判定 | 开放三种技巧动画。状态、技能加成和增能不计。 | [The maths](https://efootballexplained.com/stats/drib/) |
| 盘球 + 身体平衡 ≥ **150** | 解锁判定 | 对手从身后站立抢断，与持球人朝向夹角大于 135° 时，才可能做出该规避动作。 | [The maths](https://efootballexplained.com/stats/drib/) |
| 盘球 ≥ **99** | 收益上限 | 带球规划的额外等待归零。40 时通常等 0.05 秒，一种模式等 0.10 秒。 | [The maths](https://efootballexplained.com/stats/drib/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 速度评分 × 盘球评分 | 计算 | 带球极速 = 26.5 + 6 × √(速度评分 × 盘球评分) − 1.8 km/h。特殊模式仅扣 0.75。速度/盘球 90/70 约 28.43 km/h，80/80 约 28.70 km/h。 | [How it works](https://efootballexplained.com/stats/drib/) · [In numbers](https://efootballexplained.com/stats/drib/) · [Speed · The maths](https://efootballexplained.com/stats/speed/) |
| 速度固定 90，盘球 **60、80、90、99、120** | 样本 | 带球极速依次为 27.1、29.4、30.1、30.4、31.0 km/h。 | [In numbers](https://efootballexplained.com/stats/drib/) |
| 身高 180 cm，盘球 **40、99、120** | 交互 | 假动作播放速度约为标准的 102%、117%、122%。对应技巧技能通常按 +20，部分基础版缺技能按 −20，普通踩单车不扣。 | [The maths](https://efootballexplained.com/stats/drib/) |
| 带球起步 | 交互 | 触球规划用加速和盘球评分的几何平均，跑动主路径单读加速。珠海测得跨代引擎起步前 10 米少用 6 帧。 | [The maths](https://efootballexplained.com/stats/drib/) · [Scenario 1–3](https://efhub.com/articles/260909_2-major-changes-to-how-dribbling-feels) |
| 冲刺储备 % ≤ **80** | 场景条件 | 假动作速度计算先扣 25 点盘球，耗尽时扣 50，再应用技能修正。 | [The maths](https://efootballexplained.com/stats/drib/) |

**待查**　三种技巧动画的名称、评分映射和实跑加速度的变化量尚缺。

[属性索引](README.md)
