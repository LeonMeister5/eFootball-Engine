# 紧密控球 · Tight Possession

紧密控球缩短连续触球的最短间隔，也影响部分转向动画。带球极速由速度和盘球决定。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/tp/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 紧密控球 **60、90** | 收益拐点 | 40–59、60–89、90–120 每点分别缩短约 0.3、1.5、0.6 ms。90 以后提升放缓。 | [What a point buys](https://efootballexplained.com/stats/tp/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 紧密控球 **60、80、90、99、120** | 样本 | 最短触球间隔依次为 229、200、185、180、167 ms。90 到 99 共缩短 5 ms。 | [In numbers](https://efootballexplained.com/stats/tp/) |
| 直线慢带，速度 km/h < **20** | 场景条件 | 触球间隔固定为 0.5 秒，提高紧密控球不缩短这个间隔。 | [How it works](https://efootballexplained.com/stats/tp/) |
| 转球角度 ° ≥ **22.5、45** | 场景条件 | 从 22.5° 开始加快触球。达到 45° 后，紧密控球 40、99、120 的节奏倍率为 1.02、1.20、1.24。部分模式改读盘球。 | [The maths](https://efootballexplained.com/stats/tp/) |
| 加速与紧密控球的平均值 **40、80、99** | 交互 | 部分盘带动画播放速度为 95%、104%、115%，不计增能。冲刺储备低于 20% 时每少 1 个百分点，两项各扣 1 点。该加速效果在平均值 99 封顶。 | [The maths](https://efootballexplained.com/stats/tp/) · [Acceleration · The maths](https://efootballexplained.com/stats/accel/) |
| 爆发状态，速度 km/h < **20** | 交互 | Acceleration Burst 对应带球状态下，触球约提前 6 ms。 | [The maths](https://efootballexplained.com/stats/tp/) |
| 慢带转向 45°–67°，紧密控球 **40、99** | 样本 | 触球间隔由 0.49 降至 0.40 秒。 | [How it works](https://efootballexplained.com/stats/tp/) |

**待查**　哪种模式改读盘球？新增高频盘带技能如何改变间隔？

[属性索引](README.md)
