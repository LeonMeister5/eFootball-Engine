# 脚下力量 · Kicking Power

脚下力量主要提高射门球速，距离越近差距越小。方向和高度误差另算，球速受动作限制。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/kp/) · [版本对照](../docs/VERSION-PATTERN.md)

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 距离 ≥25 米 | 样本 | 普通、大力、控制射门每点球速增量约 0.30、0.21、0.13 km/h。 | [Shot type (25 m+)](https://efootballexplained.com/stats/kp/) · [In numbers](https://efootballexplained.com/stats/kp/) |
| 普通满力，脚下力量 **40、99** | 样本 | 5 米射门从 81.7 升到 85 km/h，15 米从 89 升到 99 km/h。 | [In numbers](https://efootballexplained.com/stats/kp/) |
| 同距离、同力量条 | 计算 | 按 40 和 99 两张速度表线性插值或外推，再受动作速度上限约束。 | [How it works](https://efootballexplained.com/stats/kp/) |
| 最快动作的限速表 **40、90、99、120** | 样本 | 上限分别为 100、120、125、130 km/h。满力射门仅应用限速削减量的 30%。 | [The maths](https://efootballexplained.com/stats/kp/) |
| 逆足精度 1 至 4 档 | 交互 | 珠海记录的最高出球速度为 100、106.7、113.3、120 km/h。 | [Weak Foot Accuracy · penalty table](https://efhub.com/articles/261019_1-weak-foot-effects-fully-revealed) |
| 脚下力量 **99** | 交互 | 接近满力点球最多加 10 km/h，满力长任意球最多加 8 km/h。 | [The maths](https://efootballexplained.com/stats/kp/) |

**待查**　哪些动作使用较低的限速表？逆足与动作上限的计算顺序待核。

[属性索引](README.md)
