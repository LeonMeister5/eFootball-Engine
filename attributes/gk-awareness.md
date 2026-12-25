# 守门员意识 · GK Awareness

守门员意识影响基础反应延迟、提前移动、站位误差、出击决策及无球加速。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/gka/) · [版本对照](../docs/VERSION-PATTERN.md)

**6.2 改动**　近射预判和响应已调整。下表为调整前的计时。

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 意识 **90、91、99** | 收益拐点 | 旧版基础延迟每点依次减少约 0.9、3.6、2.7、1.6 ms。90 到 91 单点变化最大。 | [What a point buys](https://efootballexplained.com/stats/gka/) |
| 意识达到 **49、58、67、75、84、93** | 离散变化 | 每档多允许提前 1 个周期启动。 | [The maths](https://efootballexplained.com/stats/gka/) |
| 意识 ≥ **93** | 收益上限 | 提前启动最多 6 周期，约 0.22 秒。 | [The maths](https://efootballexplained.com/stats/gka/) |
| 意识 ≥ **99** | 收益上限 | 横向站位的一项随机误差由 40 时最多 0.5 米降到零。对方传球后的额外反应延迟也归零。 | [The maths](https://efootballexplained.com/stats/gka/) · [Goalkeeping stats](https://efhub.com/articles/261116_1-a-study-of-the-five-goalkeeping-stats) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 意识 **40、80、99、120** | 样本 | 可出击球约 3.3 秒内到达时，从上次出球起的决策等待为 0.48、0.30、0.22、0.11 秒。 | [The maths](https://efootballexplained.com/stats/gka/) |
| 门将无球移动 | 计算 | 加速与守门员意识取平均，珠海给出的取整为半点向上。 | [The maths](https://efootballexplained.com/stats/gka/) · [Goalkeeping stats](https://efhub.com/articles/261116_1-a-study-of-the-five-goalkeeping-stats) |

**待查**　6.2 调整近射预判后，哪些提前移动档位仍在使用？

[属性索引](README.md)
