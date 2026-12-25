# 身体接触 · Physical Contact

身体接触主要比较双方差值，影响碰撞位移、肩部对抗、受压出球和争顶误差。速度差与碰撞方向也参与判定。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/pc/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 己方 − 对方 ≤ **-10** | 解锁判定 | 该类身体对抗进入较重反应。面对 99 对手，89 触发，90 避开。计入增能与适用的空中优势。 | [The maths](https://efootballexplained.com/stats/pc/) |
| 冲刺持球，己方领先至少 **0、15、30** | 解锁判定 | 从后方、侧面、正面承受挑战分别需要这些差值。来向角度分界为 90° 和 67.5°，还须通过平衡检查。 | [In numbers](https://efootballexplained.com/stats/pc/) · [The maths](https://efootballexplained.com/stats/pc/) |
| 卡值 ≥ **85** | 解锁判定 | 一种长传战术选择支点中锋还需身高至少 185 cm、距离 20–47 米。 | [The maths](https://efootballexplained.com/stats/pc/) |
| 己方领先 ≥ **20** | 收益上限 | 受压强力出球的该项球速损失归零。球速 ≥120 km/h 时持平损失 8.5%，落后至少 20 点损失 17%。75 km/h 时无损失。 | [The maths](https://efootballexplained.com/stats/pc/) |
| 按差值分摊碰撞，领先达到 **30** | 收益上限 | 差值从 −30 到 +30，每领先一点少承受一个百分点的推力，两端为 80% 和 20%。持球比例分摊另算。 | [In numbers](https://efootballexplained.com/stats/pc/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 持续肩撞，双方差值 **-40、0、40** | 样本 | 可抵抗约 2、3、4 秒。持球碰撞按比例分摊时，80 对 70 承受约 47% 推力。 | [The maths](https://efootballexplained.com/stats/pc/) · [How it works](https://efootballexplained.com/stats/pc/) |
| 身体接触 **40、99、120** | 样本 | 对方伸脚可绊倒自己的距离由 0.30 降至 0.20、0.16 米。 | [The maths](https://efootballexplained.com/stats/pc/) |

**待查**　哪些碰撞改按比例分摊？速度差与角度的修正顺序待核。

[属性索引](README.md)
