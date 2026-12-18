# 脚下力量 / Kicking Power

- 稳定属性 ID：kicking-power
- 目标版本：v6.2.0（2026-12-15）
- 研究状态：第一轮证据筛查；未完成当前版本验证

## 独立结论

| 结论 ID | 类型 | 内容 | 出处 | 状态 |
|---|---|---|---|---|
| kicking-power-001 | 作用 | 影响定位球球速；另有击球距离示例。 | [F](../evidence/first-pass-2026-12-15.md#f)、[R](../evidence/first-pass-2026-12-15.md#r) | 研究摘要 |
| kicking-power-002 | 交互 | 体力降低时有效值下降。 | [S](../evidence/first-pass-2026-12-15.md#s) | 研究报告待复核 |

## 阈值与收益模型

无已核实独立断点。

本轮未录入可直接供优化器使用的数值函数。来源发表日期不等同于实际测试版本；除官方注明版本外均待确认。候选断点不是正式推荐目标。


## 深度调查（2026-12-18）

目标 v6.2.1；[官方公告](https://www.konami.com/efootball/en/topic/news/6246)（2026-12-17，全部设备）未列出此属性的调整，但不能据此证明历史公式不变。

### 来源与独立结论

- KP-A：[eFootball Explained — Kicking Power](https://efootballexplained.com/stats/kp/)，What it does / How it works / In numbers / The maths；Android 11.1.1（2026-10），作者自述代码审计，独立复核及样本量未知。
- KP-B：[Amadeusz Q&A #5](https://efhub.com/articles/261001_4-amadeusz-q-a-5)，Image 8，2026-10-01，附中文原文；线性收益判断，实际构建号、平台、样本量未知。
- KP-C：[The Impact of Weak Foot Accuracy, Fully Revealed](https://www.reddit.com/r/Amadeusz/comments/1x8uc59/the_impact_of_weak_foot_accuracy_fully_revealed/)，2026-10-18，逆足表及射门球速表；英文转载，作者报告游戏内验证，未独立检查视频、样本量及构建号未知。与 KP-A 是否共享逆向来源未知，不能计为独立复测。

| ID | 类型 | 机制、条件与数值 | 来源 | 状态 |
|---|---|---|---|---|
| kicking-power-003 | 连续收益 | 普通满力远射（>=25m）限制前球速约 95+0.30×(有效属性−40) km/h，40–120；大力射门约0.21、控制射门约0.13 km/h/点；非精确函数 | KP-A In numbers / How it works；KP-B Image 8 | 历史候选 |
| kicking-power-004 | 条件交互 | 普通满力射门属性40→99：5m 球速81.7→85，15m 89→99 km/h；距离影响收益，不是属性硬阈值 | KP-A In numbers | 历史候选 |
| kicking-power-005 | 局部收益上限 | 击球动作各有速度上限；最快动作上限在属性40/90/99/120时约100/120/125/130 km/h，满力时仅施加削减量的30%；动作ID及精确边界未知 | KP-A The maths | 历史候选 |
| kicking-power-006 | 条件交互 | 点球近满力属性99最多增约10 km/h；长任意球满力属性99/120最多增8/15 km/h；基准及完整函数未知 | KP-A The maths | 历史候选 |
| kicking-power-007 | 作用 | 普通传球目标与方向不直接由脚下力量决定；部分长传动作速度上限受影响；未发现直接增加射门方向或高度误差 | KP-A Common questions | 历史候选 |
| kicking-power-008 | 局部收益上限 | 逆足精度低/中/高/极高对应球速上限100/106.7/113.3/120 km/h；中档普通远射约80有效脚下力量后受限，其他动作边界未知 | KP-C Maximum Ball Speed / Normal Shot | 历史候选 |
| kicking-power-009 | 冲突 | KP-C 控制射门表的40至120端点差约10.2 km/h，对应约0.128 km/h/点，与其标注0.085不符；KP-A约0.13；保留冲突，不采用0.085 | KP-A Shot type；KP-C Controlled Shot | 存在冲突 |

### 边界及缺口

硬阈值：null（未证实）。固定属性收益拐点：null。全局收益上限：null；120仅为报告覆盖端点。局部上限候选：当计划球速 >= 对应动作或逆足球速限制时，继续增加计划球速不必然增加实际球速；单位 km/h，输入为计划球速，动作映射及有效属性精确截断点未知。不能把卡面99或逆足中档约80推广为全局上限。体力修正完整函数、技能叠加顺序、原始中文逆足实验、当前v6.2.1独立复测均缺失。候选数值不进入正式评分。访问日期2026-12-18。

本轮状态：researched（完成调查及缺口记录，不代表当前版验证）。
