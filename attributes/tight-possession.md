# 紧密控球 / Tight Possession

- 稳定属性 ID：tight-possession
- 目标版本：v6.2.0（2026-12-15）
- 研究状态：第一轮证据筛查；未完成当前版本验证

## 独立结论

| 结论 ID | 类型 | 内容 | 出处 | 状态 |
|---|---|---|---|---|
| tight-possession-001 | 作用 | 低速持球转向及触球节奏。 | [L](../evidence/first-pass-2026-12-15.md#l)、[E](../evidence/first-pass-2026-12-15.md#e) | 二手待复核 |
| tight-possession-002 | 版本 | 2027版低速盘带和转向已有专门测试，需取得完整结果。 | [DR](../evidence/first-pass-2026-12-15.md#dr) | 实验摘要 |

## 阈值与收益模型

无已核实断点。

本轮未录入可直接供优化器使用的数值函数。来源发表日期不等同于实际测试版本；除官方注明版本外均待确认。候选断点不是正式推荐目标。

## 2026-12-16 深度调查

证据 tight-possession-E02：[专项逆向报告](https://efootballexplained.com/stats/tp/)，作者署名未确认，报告自称审计 Android 11.1.1（2026-10）；访问2026-12-16。样本量、原始代码和独立复现未知。官方 [v6.2.0移动端公告](https://www.konami.com/efootball/en-us/topic/news/6189)（2026-12-03）不能证明旧函数未改变。以下均为历史版本候选，不进入正式优化器。

| 结论 ID | 类型 | 内容 | 原文定位（E02） | 状态 |
|---|---|---|---|---|
| tight-possession-003 | 收益拐点 | 60、90为最短触球间隔候选拐点；60/90/120对应0.229/0.185/0.167秒，90并非上限。 | In numbers; What a point buys | 候选 |
| tight-possession-004 | 条件 | 速度<20 km/h时直线慢带间隔0.5秒，不随属性变化；转角45–67°时40至99对应0.49至0.40秒。 | How it works | 候选 |
| tight-possession-005 | 联合属性 | 部分动画使用加速与紧密控球平均值；40/80/99对应播放倍率0.95/1.04/1.15，增能不计。 | The maths: Bend | 候选 |
| tight-possession-006 | 修正 | 冲刺储备低于20%时上述动画两属性各扣(20−储备百分数)点；具体取整未知。 | The maths: Limit | 候选 |

珠海2026-09-09 [版本对照实验](https://efhub.com/articles/260909_2-major-changes-to-how-dribbling-feels) Scenario 2–3 支持转向表现具有版本依赖性，但不能验证独立属性曲线。未发现已核实属性硬阈值或统一上限；20 km/h为状态边界而非属性阈值。

完整公式、有效值修正叠加及当前版验证仍缺失；未知不补造。边界输入未明确者不假定为面板值。
