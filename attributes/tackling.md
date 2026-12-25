# 抢断 · Tackling

抢断影响伸脚角度、站抢与铲球范围、铲球速度和接触误差，也决定断下对方来球时的第一脚推球。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/tack/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 铲球输入达到 **60、70、85、100** | 离散变化 | 速度倍率从 0.93 依次升至 0.97、1、1.05、1.10。铲球技能在铲球时 +5。 | [In numbers](https://efootballexplained.com/stats/tack/) · [The maths](https://efootballexplained.com/stats/tack/) |
| 抢断 **75** | 离散变化 | 另一项抢断计时变化 1 周期。 | [The maths](https://efootballexplained.com/stats/tack/) |
| 抢断达到 **120** | 收益上限 | 随机接触误差降至零。40 为全量，80 为一半。低抢断导致封堵后球速保留过多的附加项也在 120 归零。 | [The maths](https://efootballexplained.com/stats/tack/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 抢断 **40、99、120** | 样本 | 远距离伸脚允许调整的角度为 0°、11.25°、15°。大多数普通站抢使用固定角度。 | [The maths](https://efootballexplained.com/stats/tack/) |
| 跑速 km/h **22、30、33** | 场景条件 | 22 起站抢额外范围缩小，30 时只剩两成。铲球固定范围部分从 2 降到 30 时的 0.55，33 时归零。 | [How it works](https://efootballexplained.com/stats/tack/) · [The maths](https://efootballexplained.com/stats/tack/) |
| 拦截对方来球 | 交互 | 抢断控制接触后推球量，控球控制可干净停下的球速界线。 | [The maths](https://efootballexplained.com/stats/tack/) |

**待查**　伸展值的单位和 75 档计时对应的动作阶段尚未定位。

[属性索引](README.md)
