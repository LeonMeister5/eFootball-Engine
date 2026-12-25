# 身体平衡 · Balance

身体平衡影响踉跄后恢复、肩撞规避与滑铲躲避。是否倒地取决于碰撞和抢断条件。普通转向与射门不直接读取平衡。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/balance/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 平衡达到 **75、83、89、95、100、110、120** | 离散变化 | 适用踉跄的额外计时依次为 4、3、2、1、0、−1、−2 个周期。手控只有一种踉跄保留这项。 | [How it works](https://efootballexplained.com/stats/balance/) · [In numbers](https://efootballexplained.com/stats/balance/) |
| 平衡达到 **41、81** | 离散变化 | 退出肩并肩对抗的额外等待由 2 周期降至 1、0 周期。 | [The maths](https://efootballexplained.com/stats/balance/) |
| 平衡达到 **82** | 收益上限 | 4 米内滑铲自动规避检查的跳过率降至零。60 为 42%，70 为 12%。 | [In numbers](https://efootballexplained.com/stats/balance/) |
| 盘球 + 平衡 ≥ **150** | 解锁判定 | 站抢从身后超过 135° 发起时，持球人才能触发该规避动作。正侧面无此门槛。 | [The maths](https://efootballexplained.com/stats/balance/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 持球速度 11–25 km/h，平衡 **40、80、99、120** | 样本 | 尝试扛过肩撞所需最小来向角约 135°、112°、56°、45°。能否继续跑还取决于身体接触。 | [The maths](https://efootballexplained.com/stats/balance/) |

**待查**　手控时哪种踉跄保留额外等待？负计时能提前退出多少？

[属性索引](README.md)
