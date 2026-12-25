# 积极性 · Aggression

积极性决定远距离抢断能从多远发动，也影响 AI 逼抢和切换盯人方式。犯规、出牌及抢断成功判定均不直接读取它。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/aggr/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 积极性 **60** | 收益拐点 | 远距离抢断起动范围此前固定为 2 米，此后每点约增 8.6 厘米。80 时约 3.7 米。 | [What a point buys](https://efootballexplained.com/stats/aggr/) · [In numbers](https://efootballexplained.com/stats/aggr/) |
| 积极性 ≥ **95** | 收益上限 | 该类抢断的最远起动距离为 5 米。 | [What a point buys](https://efootballexplained.com/stats/aggr/) · [In numbers](https://efootballexplained.com/stats/aggr/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 积极性 **40、99、110** | 样本 | 另一抢断变体要求球离持球人至少约 1.2、0.2、0 米。 | [The maths](https://efootballexplained.com/stats/aggr/) |
| 积极性 **50、99、120** | 样本 | AI 切换盯人模式的距离范围从 10 米缩至 4 米、1 米。手控球员排除在外。 | [The maths](https://efootballexplained.com/stats/aggr/) |

**待查**　手动施压指令启用时，积极性对跑速的贡献有多大？

[属性索引](README.md)
