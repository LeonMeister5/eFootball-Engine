# 防守参与度 · Defensive Engagement

防守参与度决定 AI 何时跟防、切传球路线、回冲归位和加入夹抢。不同任务各有计时。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/de/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 防守参与度 **60、85** | 收益拐点 | 跟防等待在 40、60、85、99、120 分别为 1.85、0.89、0.41、0.22、0.04 秒。85 后仍缩短。 | [What a point buys](https://efootballexplained.com/stats/de/) · [How it works](https://efootballexplained.com/stats/de/) |
| 正常体力 **65** | 收益上限 | 丢球后转防的提速停止。低进攻档时上限为 50，体力 ≤20% 时可升至 80。 | [The maths](https://efootballexplained.com/stats/de/) |
| 切线输入 ≥ **99** | 收益上限 | 出球后开始封传球路线的等待归零。50 及以下为 0.74 秒，85 为 0.22 秒。夹抢时全队跳过。 | [How it works](https://efootballexplained.com/stats/de/) · [The maths](https://efootballexplained.com/stats/de/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 距阵型目标，米 | 计算 | 距离超过 19 − 0.1 × 防守参与度时冲刺归位。回追 +5。对手在 6 米内时距离要求最多再加 5 米，65 起无附加。 | [The maths](https://efootballexplained.com/stats/de/) |
| 拦截技能 | 交互 | 切线等待、重新规划和切线冲刺输入 +5。切线重算在 40、99、120 时分别间隔 13、4、1 周期。 | [The maths](https://efootballexplained.com/stats/de/) |
| 第二人施压 **40、99、120** | 交互 | 出球后等待 0.59、0.44、0.41 秒。破坏者对应 0.52、0.33、0.30 秒。 | [The maths](https://efootballexplained.com/stats/de/) |

**待查**　哪条球队指令可以跳过切线等待？手控防守何时交给 AI 选速？

[属性索引](README.md)
