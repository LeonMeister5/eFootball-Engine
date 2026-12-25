# 头球 · Heading

头球影响头球方向误差、部分动作的球速和选择。争顶后的出球偏差还看双方身体条件。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/head/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 头球评分输入 **60、90** | 收益拐点 | 40–59、60–89、90–99 每点增加约 0.5、2.7、1.1 分精度。 | [What a point buys](https://efootballexplained.com/stats/head/) · [Passing and Finishing](https://efhub.com/articles/261019_3-passing-and-finishing-the-threshold-is-90-for-both) |
| 卡值 ≥ **86** | 解锁判定 | 部分锐角头球优先尝试另一动画，该分支的最高球速相同。 | [The maths](https://efootballexplained.com/stats/head/) |
| 头球 − 射门 > **10** | 解锁判定 | 距目标不足 8 米时优先尝试头球。有头球技能也满足该条件。 | [The maths](https://efootballexplained.com/stats/head/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 头球 **70、90、99、120** | 样本 | 主力强力头球动画的球速增量依次为 1.3、8.1、10、15.2 km/h。普通动画约取七成。 | [In numbers](https://efootballexplained.com/stats/head/) |
| 双方差值，己方减对方 **-30、30** | 计算 | D = 头球差 + 跳跃差 + 身体接触差 + 身高差(cm)/2，空中优势给持有方加 5。有效区间为 −30 至 30，与距离共同影响出球偏差。 | [The maths](https://efootballexplained.com/stats/head/) |
| 跑动头球 **40、99** | 交互 | 跑动质量损失上限从 70% 降至 10%。约 11–16 km/h 后开始受影响，跑向和朝向不一致时更早。 | [The maths](https://efootballexplained.com/stats/head/) |

**待查**　对抗差值溢出的实际可达范围、极端身高和技能叠加顺序待核。

[属性索引](README.md)
