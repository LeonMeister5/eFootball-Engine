# 体力 · Stamina

体力决定总容量，移动速度决定消耗。持球冲刺另有短期储备，两者影响不同的属性和动作。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/stamina/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 体力 **70、90、95、100** | 收益拐点 | 以体力 80 的容量为基准，五段每点约加基准量的 1.3%、2.0%、3.4%、3.6%、2.2%。 | [What a point buys](https://efootballexplained.com/stats/stamina/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 体力 **70、80、90、99、120** | 样本 | 相对容量为 0.80、1、1.22、1.53、2.00 倍。中场休息按位置恢复固定量。 | [In numbers](https://efootballexplained.com/stats/stamina/) · [The maths](https://efootballexplained.com/stats/stamina/) |
| 移动速度 km/h **8、13.5** | 场景条件 | 通常 8 以内恢复，至 13.5 轻度消耗，13.5–19 已约为全速消耗的四分之三。死球期间主槽通常冻结。 | [How it works](https://efootballexplained.com/stats/stamina/) |
| 主槽剩余 % **70、10** | 场景条件 | 低于 70% 开始衰减，10% 及以下双速乘 0.90，身体接触、平衡、脚下力量、跳跃、盘球、控球、射门、地传、空传乘 0.80。增能额外点保留。 | [The maths](https://efootballexplained.com/stats/stamina/) · [§1 · stamina](https://efhub.com/articles/261019_2-stamina-changes-these-cards-stand-to-benefit) |
| 主槽剩余 % < **20** | 场景条件 | 才可能出现非接触受伤。 | [The maths](https://efootballexplained.com/stats/stamina/) |
| 持球速度 km/h > **22** | 场景条件 | 约 3 秒耗完整条冲刺储备。失去球权后约 7 秒回满，慢带约 12 秒。主槽疲劳会将储备容量压低至最低两成。 | [The maths](https://efootballexplained.com/stats/stamina/) |
| 冲刺储备 % **80、20、0** | 场景条件 | ≤80% 时假动作盘球扣 25，耗尽扣 50。低于 20% 时射门、地传、空传、脚下力量最多扣 5，带球动画也变慢。 | [The maths](https://efootballexplained.com/stats/stamina/) |

**待查**　哪个球队指令会使站立也消耗体力？衰减与状态修正的先后顺序仍缺。

[属性索引](README.md)
