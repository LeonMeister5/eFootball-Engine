# 守门员解围 · GK Parrying

守门员解围决定扑出动作的伸展与计时，也改变扑出时的球速和方向参数。抱球另算。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/gkp/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 解围达到 **59、90** | 离散变化 | 扑出额外等待由 2 周期减至 1、0 周期，90 后此项不再缩短。 | [How it works](https://efootballexplained.com/stats/gkp/) · [Goalkeeping stats](https://efhub.com/articles/261116_1-a-study-of-the-five-goalkeeping-stats) |
| 解围 > **100** | 收益拐点 | 扑救评分只计算超过部分的一半。扑出参数仍按全值计算。 | [The maths](https://efootballexplained.com/stats/gkp/) · [How it works](https://efootballexplained.com/stats/gkp/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 解围 **40、60、90、99、120** | 样本 | 扑出动作最大伸展倍率约为 0.90、0.97、1.09、1.12、1.16。 | [In numbers](https://efootballexplained.com/stats/gkp/) · [How it works](https://efootballexplained.com/stats/gkp/) |
| 解围 **40、99** | 样本 | 两类方向参数分别从 1 升至 25、15 升至 70。另一个球速界线在 60 到 120 间由 30 升至 40 km/h。 | [The maths](https://efootballexplained.com/stats/gkp/) |

**待查**　方向参数与实际反弹角、落点之间的映射仍缺。

[属性索引](README.md)
