# 守门员接球 · GK Catching

守门员接球提高可抱住的球速上限，并影响抱球动作的等待和伸展。扑出球另读解围。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/gkc/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 接球扑救评分达到 **59、90** | 离散变化 | 额外等待由 2 周期减至 1、0 周期。 | [The maths](https://efootballexplained.com/stats/gkc/) |
| 接球达到 **99** | 收益上限 | 可抱住的最高球速约 110 km/h，增能不再提高该界线。40 时约 92，60 时 98，80 时 104。 | [How it works](https://efootballexplained.com/stats/gkc/) · [In numbers](https://efootballexplained.com/stats/gkc/) |
| 扑救属性 > **100** | 收益拐点 | 普通扑救评分只计超出部分的一半，120 按 110。低于 90 的评分另扣 2%。 | [The maths](https://efootballexplained.com/stats/gkc/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 抱住慢球，km/h < **50** | 场景条件 | 跳过上述两项评分修正，取接球、反应、覆盖三者最高值。 | [The maths](https://efootballexplained.com/stats/gkc/) |
| 接球 **40、99** | 样本 | 对方射门后不可抱球的初始时间从 0.37 降到 0.22 秒。动作切换另看 64–90 km/h 的较低界线，随距离和球高变化。 | [The maths](https://efootballexplained.com/stats/gkc/) · [How it works](https://efootballexplained.com/stats/gkc/) |

**待查**　珠海标出的 91 和 100 涉及哪些伸展分支？原图公式待核。

[属性索引](README.md)
