# 定位球 / Set Piece Taking

- 稳定属性 ID：set-piece-taking
- 目标版本：v6.2.0（2026-12-15）
- 研究状态：第一轮证据筛查；未完成当前版本验证

## 独立结论

| 结论 ID | 类型 | 内容 | 出处 | 状态 |
|---|---|---|---|---|
| set-piece-taking-001 | 作用 | 力量条方式的定位球精度及旋转计算。 | [F](../evidence/first-pass-2026-12-15.md#f) | 研究摘要 |

## 阈值与收益模型

数值阈值未知。

本轮未录入可直接供优化器使用的数值函数。来源发表日期不等同于实际测试版本；除官方注明版本外均待确认。候选断点不是正式推荐目标。

## 2026-12-16 深度调查（partial）

证据 S1：[Set Piece Taking](https://efootballexplained.com/stats/sp/)，eFootball Explained，章节 How it works / In numbers / The maths，Android 11.1.1，2026-10；作者报告代码审计，非本项目独立复现，样本数、函数地址未知。访问 2026-12-16。
S2：[Penalty Specialist](https://efootballexplained.com/skills/penalty-specialist/)，The maths，同版本同来源，不算独立证据。
S3：[官方 v6.2.0 移动端公告](https://www.konami.com/efootball/zh-cn/topic/news/6189)，2026-12-03；仅版本背景。
S4：[Forensic Lab](https://efootball-lab.com/en/stats/9)，Hard Engine Mechanics / Mathematical formula，实际版本及原始数据未知。
S5：[官方 v5.0.0](https://www.konami.com/efootball/en-us/page/v5/versioninfo_v5-00)，Kicking / Set Pieces，历史低传精度读取错误修复及操作改版。

| ID | 机制及条件 | 分类与状态 | 来源 |
|---|---|---|---|
| set-piece-taking-002 | 直接任意球原轨迹入球且距门柱1米内，可能重新抽取误差；属性60/70/80/90/99对应57/30/11/约2.5/1%，不是进球率 | 连续收益候选；90非硬阈值，精确函数未知 | S1 The maths / In numbers |
| set-piece-taking-003 | 任意球射门、长任意球及部分长距离重启踢球的随机误差倍率：40/60/90/99/120对应0.63/0.58/0.44/0.41/0.34；增能有效，逆自然弧线方向按少5点计算 | 连续收益候选；99非上限，严格拐点及上限未知 | S1 The maths |
| set-piece-taking-004 | 定位球侧旋输入=0.6×弧度+0.4×定位球；输出函数未知 | 历史候选 | S1 The maths |
| set-piece-taking-005 | 点球瞄准误差输入=0.6×定位球+0.4×射门；移动端实际施加误差步骤关闭，CPU规划仍读取；Penalty Specialist改变该误差限制 | 历史候选；其他平台未知 | S1/S2 The maths |
| set-piece-taking-006 | S4声称88时误差低于10cm、93零方差，同时其公式下限为6cm；内部不一致且缺可定位原始实验，不采纳75/88/93为硬阈值 | 冲突/证据不足 | S4 |
| set-piece-taking-007 | 运动战不读取该定位球误差；角球、球门球是否属于上述长重启动作尚未映射 | 历史候选/未知 | S1 Common questions |

当前 v6.2.0 尚无独立复测；未找到珠海专项原文，需继续查第一轮 F 原始出处及独立属性扫描。所有数值仅历史候选，不进入正式优化器。硬阈值、严格收益拐点、整体收益上限均未知。
