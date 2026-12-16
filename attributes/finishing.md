# 射门 / Finishing

- 稳定属性 ID：finishing
- 目标版本：v6.2.0（2026-12-15）
- 研究状态：第一轮证据筛查；未完成当前版本验证

## 独立结论

| 结论 ID | 类型 | 内容 | 出处 | 状态 |
|---|---|---|---|---|
| finishing-001 | 作用 | 射门准确性系数。 | [P](../evidence/first-pass-2026-12-15.md#p) | 逆向报告待复核 |
| finishing-002 | 断点 | 报告称 q 在60、90分段。 | [P](../evidence/first-pass-2026-12-15.md#p) | 候选断点 |
| finishing-003 | 交互 | Sprint Shot 的触发使用实际跑速而非射门面板阈值。 | [C](../evidence/first-pass-2026-12-15.md#c) | 技能报告待复核 |

## 阈值与收益模型

不等于90以上无收益。

本轮未录入可直接供优化器使用的数值函数。来源发表日期不等同于实际测试版本；除官方注明版本外均待确认。候选断点不是正式推荐目标。

## 2026-12-16 深度调查（partial）

目标国际服 v6.2.0；以下均为历史候选，不进入优化器。

来源：
- FIN-A：Amadeusz，2026-10-19，[原文](https://efhub.com/articles/261019_3-passing-and-finishing-the-threshold-is-90-for-both)，Accuracy Coefficient q: Finishing and Heading。实际测试版本、平台、样本数未知；AI 辅助分析，公式图片未读取。
- FIN-B：[eFootball Explained: Finishing](https://efootballexplained.com/stats/fin/)，Android 11.1.1（2026-10），What a point buys / How it works / The maths；作者自述代码审计，未独立复现，样本数未知。
- FIN-C：科乐美 [2026-12-03 主机更新](https://www.konami.com/efootball/zh-cn/topic/news/6188)；v6.2.0 改变近距离门将反应与动画，不能以进球率变化直接推断射门属性函数。
- 访问日期均为 2026-12-16。

| ID | 类型 | 机制、边界及条件 | 来源 / 状态 |
|---|---|---|---|
| finishing-004 | benefit_breakpoint | 准确评分在60、90分段；报告的每点增量依次为0.5、2.7、1.1（评分单位，非进球率）；有效输入含增能，完整截距及取整未知 | FIN-A/B，历史候选 |
| finishing-005 | 作用 | 干净运动战脚射中提高准确性主要改变误差分布；力量条与击球方式决定最大偏差，困难触球另有修正；不直接提高球速 | FIN-B How it works，历史候选 |
| finishing-006 | 离散计时边界 | 惊艳射门达到84时准备动作减少一次更新，约0.04秒；具体输入修正、动画ID未知，非通用硬阈值 | FIN-B What it does，历史候选 |
| finishing-007 | hard_threshold（联合条件） | 距门不足8米，Heading − Finishing > 10 或拥有头球技能时优先尝试头球；不是保证触发，输入类型未知 | FIN-B The maths，历史候选 |
| finishing-008 | 交互 | 点球瞄准候选联合值0.6×定位球+0.4×射门；报告称移动端实际踢球随机误差步骤关闭，AI规划仍读取；不可推广至任意平台 | FIN-B The maths，历史候选 |

收益上限未知；90不是封顶。99以上仍可能有效。当前版独立属性扫描、惊艳动作逐帧复测、公式图片、逆足和技能叠加顺序、平台差异仍缺；两篇逆向报告是否共享分析来源未知，不能视为独立复现。下一轮补查独立实验及官方射门机制公告。

## 2026-12-16 补充调查（researched）

- FIN-D：eFootball Explained，[Snap Strike](https://efootballexplained.com/skills/snap-strike/)，How it works / Which stats it reads / The maths；Android 11.1.1（2026-10），访问2026-12-16。同站证据，不算独立复现。
- FIN-E：[Forensic Lab 射门技能综述](https://efootball-lab.com/en/articles/shooting-skills-engine-mechanics)，2026-12-12，技能表；实际测试版本、样本及独立性未知，仅支持技能定性描述。

finishing-009（历史候选，补充006）：普通惊艳射门在有效射门>=84时由9降至8更新周期；Snap Strike在>=79时由7降至6周期。每周期1/27秒；增能计入，逆足及临时技能属性加成不计。至120无更多计时档，属于局部收益上限而非整个射门封顶。存在一种未识别的特殊惊艳动作例外。来源 FIN-B The maths、FIN-D。当前版复测未知。

finishing-010（历史候选）：FIN-B In numbers 中常规射门（90%力量、惯用脚、静止、无压迫、非直接射门）在60/90/99的平均偏角为3.4/2.5/2.4度；困难触球（50%力量，含失误）为16.4/10.8/10.0度。不同条件不可直接比较绝对收益；完整概率函数未知。

本轮调查结束，不等于机制证实。独立逐帧实验、公式图片、当前v6.2.0扫描、特殊动画ID仍缺；不进入正式优化器。
