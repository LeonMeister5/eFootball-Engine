# 速度 · Speed

速度决定冲刺上限。带球极速同时取决于盘球。步行和普通跑速不随速度属性变化。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/speed/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 速度 **60、90** | 收益拐点 | 40–59、60–89、90–120 每点约增加 0.027、0.145、0.061 km/h。 | [What a point buys](https://efootballexplained.com/stats/speed/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 速度 **60、80、90、99、120** | 样本 | 计划极速约为 27.6、30.5、31.9、32.5、33.8 km/h。最快跑动动画约 32.5 km/h。 | [In numbers](https://efootballexplained.com/stats/speed/) · [The maths](https://efootballexplained.com/stats/speed/) |
| 内部评分 | 计算 | 带球极速 = 26.5 + 6 × √(速度评分 × 盘球评分) − 扣减值，单位 km/h。通常扣 1.8，特殊带球状态扣 0.75。 | [The maths](https://efootballexplained.com/stats/speed/) |
| 加速 80，速度 **40、80、90、99** | 样本 | 40 米计划用时约 5.80、5.40、5.28、5.24 秒。90 与 99 相差约 0.04 秒。 | [In numbers](https://efootballexplained.com/stats/speed/) |
| 剩余体力 % **70、10** | 交互 | 低于 70% 开始衰减，10% 时倍率降到 0.9，增能额外点数保留。 | [The maths](https://efootballexplained.com/stats/speed/) · [§1 · stamina](https://efhub.com/articles/261019_2-stamina-changes-these-cards-stand-to-benefit) |

**待查**　99 以上的计划极速能否完全反映在实际位移上？特殊带球模式对应哪个操作？

[属性索引](README.md)
