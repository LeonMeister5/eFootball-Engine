# 射门 · Finishing

射门降低脚射大幅打偏的概率，加快部分射门动作。出球速度主要看脚下力量与力量条。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/fin/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 准确性输入 **60、90** | 收益拐点 | 40–59、60–89、90–120 每点增加内部精度约 0.5、2.7、1.1 分。 | [What a point buys](https://efootballexplained.com/stats/fin/) · [Passing and Finishing](https://efhub.com/articles/261019_3-passing-and-finishing-the-threshold-is-90-for-both) |
| 有 Snap Strike，射门 ≥ **79** | 离散变化 | 大力射门准备由 7 降到 6 周期，约 0.26 → 0.22 秒。 | [The maths](https://efootballexplained.com/stats/fin/) |
| 无 Snap Strike，射门 ≥ **84** | 离散变化 | 准备由 9 降到 8 周期，约 0.33 → 0.30 秒。两条路径均无更高档，技能精度加成及逆足惩罚不参与。 | [The maths](https://efootballexplained.com/stats/fin/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 射门 **60、80、90、99、120** | 样本 | 惯用脚静止无压迫，停稳后 90% 力量脚射，平均偏差为 3.4°、2.6°、2.5°、2.4°、2.2°。 | [In numbers](https://efootballexplained.com/stats/fin/) |
| 别扭触球，射门 **40、99** | 交互 | 踢呲概率从 90% 降至 60%。高速来球和高速跑动也可能触发。精度技能同类取最高值。 | [The maths](https://efootballexplained.com/stats/fin/) |
| 距目标不足 8 米 | 交互 | 头球比射门高超过 10 点或有头球技能，优先尝试头球。任意球误差另读定位球。 | [The maths](https://efootballexplained.com/stats/fin/) |

**待查**　哪种手动射门设置关闭踢呲判定？比赛全局加成在哪些模式生效？

[属性索引](README.md)
