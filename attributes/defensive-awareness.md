# 防守意识 / Defensive Awareness

- 稳定属性 ID：defensive-awareness
- 目标版本：v6.2.0（2026-12-15）
- 研究状态：第一轮证据筛查；未完成当前版本验证

## 独立结论

| 结论 ID | 类型 | 内容 | 出处 | 状态 |
|---|---|---|---|---|
| defensive-awareness-001 | 作用 | 盯人时加速受其影响。 | [K5](../evidence/first-pass-2026-12-15.md#k5) | 官方历史 |
| defensive-awareness-002 | 条件 | 近期研究指出部分持球者对位在手控下也可能触发平均值机制；不适用于所有回追或封线。 | [D](../evidence/first-pass-2026-12-15.md#d) | 研究摘要 |

## 阈值与收益模型

具体平均值、触发条件及断点需全文，不采纳70为普遍上限。

本轮未录入可直接供优化器使用的数值函数。来源发表日期不等同于实际测试版本；除官方注明版本外均待确认。候选断点不是正式推荐目标。

## 2026-12-16 深度调查（partial）

目标国际服 v6.2.0：官方 [2026-12-03 公告](https://www.konami.com/efootball/en-us/topic/news/6188)；未取得本版本完整属性扫描。

证据（访问 2026-12-16）：
- DA-E1：[Amadeusz, The Mechanic That Overhauls Defender Builds](https://efhub.com/articles/261207_8-the-mechanic-that-overhauls-defender-builds)，2026-12-07，正文对位选择及结论段；实际测试版本、平台、样本量未明确。
- DA-E2：[eFootball Explained, Defensive Awareness](https://efootballexplained.com/stats/da/)，How it works / In numbers / The maths；Android 11.1.1，2026-10，历史代码审计，未独立复现。
- DA-E3：[Konami v6.0.0](https://www.konami.com/efootball/en/topic/news/5640)，Defence 段，官方确认 AI 对盘带反应与防守意识相关，未公布数值。
- DA-E4：[Forensic Lab](https://efootball-lab.com/en/articles/defensive-awareness)，tracking cadence 段；实际测试版本及独立性未知。
- DA-E5：[eFootball Lab 视频](https://www.youtube.com/watch?v=XJnvqNA1x0M)，02:29，v5.2.2，2026-02-05；仅核查作者描述，未复核画面，不作为独立数值验证。

| 结论 ID | 机制与条件 | 分类/边界 | 证据与状态 |
|---|---|---|---|
| defensive-awareness-003 | 特定盯人或持球者对位使用 (加速+防守意识)/2；手控也可能触发对位，普通手控回撤不适用；约7米是初选距离而非持续生效半径 | 联合输入，非全局加速替代 | DA-E1/E2，候选 |
| defensive-awareness-004 | AI盯人目标刷新，基础更新周期数：<=60:12；>=61:10；>=71:8；>=81:6；>=91:4；>=96:3；>=101:2；>=106:1。每周期约37ms，实战可延长至2倍 | 离散计时边界；106为表内局部最低等待 | DA-E2，历史候选 |
| defensive-awareness-005 | 盯人技能对上述表局部+5，含增能的比赛值参与，技能修正封顶99；86可跨91档，不能借技能跨101档 | 条件性边界 | DA-E2，历史候选 |
| defensive-awareness-006 | 封堵计时判定 >=65 从4周期变3周期，手控亦适用 | 离散边界及局部上限 | DA-E2，历史候选 |
| defensive-awareness-007 | AI阵型目标点修正比例 <=50 为0.75，至75升至1；>=75局部饱和，不是跑速上限 | 局部收益上限75 | DA-E2，历史候选 |
| defensive-awareness-008 | 封堵动作伸展倍率（相对40）在60/80/99/120约为2/3/4/5；防守封堵技能局部+5可超过99 | 连续收益，120为已报告端点，非全局上限 | DA-E2，历史候选 |
| defensive-awareness-009 | AI重新瞄准等待在40/80/99/120为11/5/1/0周期；手控触发条件未知 | 离散计时，120报告为零等待 | DA-E2，历史候选 |

冲突：DA-E4 使用54Hz换算且同页给出不同盯人档位，DA-E2 为约27Hz；不能合并或认定独立复现。DA-E4 的距离/视野公式不采纳。官方历史定性确认不等于当前版数值确认。完整函数、有效值截断、技能叠加、独立逐帧扫描及珠海测试版本仍缺；候选不进入优化器。下一轮优先补查联合输入60/90拐点与技能原文。
