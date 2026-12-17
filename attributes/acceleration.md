# 加速 / Acceleration

- 稳定属性 ID：acceleration
- 目标版本：v6.2.0（2026-12-15）
- 研究状态：第一轮证据筛查；未完成当前版本验证

## 独立结论

| 结论 ID | 类型 | 内容 | 出处 | 状态 |
|---|---|---|---|---|
| acceleration-001 | 作用 | 起步和不同速度区间的提速表现。 | [K5](../evidence/first-pass-2026-12-15.md#k5)、[A](../evidence/first-pass-2026-12-15.md#a) | 官方历史/研究摘要 |
| acceleration-002 | 断点 | 二手资料称2027为60、90，旧88不再适用；需原始研究。 | [Q](../evidence/first-pass-2026-12-15.md#q) | 低置信候选 |
| acceleration-003 | 交互 | 门将移动计算涉及与门将意识的平均值。 | [G](../evidence/first-pass-2026-12-15.md#g) | 研究报告待复核 |

## 阈值与收益模型

不能假定所有动作使用同一加速函数。

本轮未录入可直接供优化器使用的数值函数。来源发表日期不等同于实际测试版本；除官方注明版本外均待确认。候选断点不是正式推荐目标。

## 2026-12-18 深度调查（目标 v6.2.1）

来源（访问 2026-12-18）：
- A1：[eFootball Explained, Acceleration](https://efootballexplained.com/stats/accel/)，章节 What a point buys / How it works / In numbers / The maths；Android 11.1.1，2026-10，作者自述代码审计，非独立复测；样本量 null。
- A2：[Amadeusz 研究英文转载](https://www.reddit.com/r/Amadeusz/comments/1x84u4f/unlocking_the_acceleration_threshold/)，2026-10-17，正文首段及步频说明；2027赛季，具体构建及平台 null；原中文和图未核。
- A3：[eFootball Lab](https://www.youtube.com/watch?v=h4sRqA8b7Pk)，2026-03-16，视频描述及章节 00:29（仅描述已读，视频未核）；转述旧实验，不算独立复测。
- A4：[KONAMI 官方公告](https://www.konami.com/efootball/en/topic/news/6246)，2026-12-17，全平台 v6.2.1；未公布加速函数，不能证明旧机制未变。

| ID | 机制 / 条件 | 边界与效果 | 来源 | 状态 |
|---|---|---|---|---|
| acceleration-004 | 静止起跑，速度80 | 候选收益拐点 >=60、>=90；属性40–59、60–89、90–120每点约节省7、30、9ms；输入有效值映射未完整取得 | A1 What a point buys | 历史候选 |
| acceleration-005 | 提速阶段 | 15及22.5 km/h为速度阶段边界，不是属性硬阈值；40至99时首阶段推力增34%，其余53% | A1 How it works | 历史候选 |
| acceleration-006 | 固定速度80，理论到极速 | 加速60/80/90/99/120对应3.20/2.56/2.31/2.22/2.04秒；120仅观察端点，99非该模型上限 | A1 In numbers | 历史计算 |
| acceleration-007 | 步频 | 旧88边界由A2转载明确撤回；A3旧实验的91收益变化不可迁移至新版；当前硬阈值 null | A2 首段；A3 描述 | 旧版与新版冲突 |
| acceleration-008 | 带球 | 基础提速读加速；触球规划另读 sqrt(加速评分×盘球评分)，实际贡献未知；触球动画读加速与紧密控球平均值，>=99局部上限候选 | A1 The maths | 历史候选 |
| acceleration-009 | AI任务 | 特定压迫/盯人/进攻跑位及门将任务读加速与相应意识平均值；手控是否适用未知 | A1 The maths | 历史候选 |
| acceleration-010 | 疲劳及技能 | 剩余体力<70%候选衰减起点，10%时倍率0.90，增能点据称豁免；Acceleration Burst仅特定带球状态且速度<20km/h时提速+2.5% | A1 Limit / Condition | 历史候选 |

完整分段函数、评分映射、动作ID、原始中文实验、独立逆向及v6.2.1复测均缺失。此前另一逆向报告的耗时差异尚未对齐条件，不合并。全局硬阈值及收益上限未知；不将候选录入正式评分。调查状态 researched，不代表当前版本机制已验证。
