# 弧度 / Curl

- 稳定属性 ID：curl
- 目标版本：v6.2.0（2026-12-15）
- 研究状态：第一轮证据筛查；未完成当前版本验证

## 独立结论

| 结论 ID | 类型 | 内容 | 出处 | 状态 |
|---|---|---|---|---|
| curl-001 | 作用 | 力量条方式定位球旋转与定位球属性共同作用。 | [F](../evidence/first-pass-2026-12-15.md#f) | 研究摘要 |
| curl-002 | 交互 | 逆足可能降低有效弧度。 | [W](../evidence/first-pass-2026-12-15.md#w) | 逆向摘要 |

## 阈值与收益模型

普通运动战弧线的曲线待查。

本轮未录入可直接供优化器使用的数值函数。来源发表日期不等同于实际测试版本；除官方注明版本外均待确认。候选断点不是正式推荐目标。

## 2026-12-16 深度调查（partial）

C1：[Curl](https://efootballexplained.com/stats/curl/)，eFootball Explained，Android 11.1.1，2026-10，作者报告代码审计；访问2026-12-16，样本、函数地址未知。
C2：Amadeusz，[Weak Foot Effects](https://efhub.com/articles/261019_1-weak-foot-effects-fully-revealed)，2026-10-19，首表及实测说明；实际版本、平台、样本未知，未复核视频。访问2026-12-16。
C3：[官方v6.0.0](https://www.konami.com/efootball/en/page/v6/versioninfo_v6-00)，Kicking / Set Piece；新增弧线传球动作并调整任意球轨迹。C4：[官方v6.2.0](https://www.konami.com/efootball/zh-cn/topic/news/6189)，2026-12-03，移动端版本背景，非属性复测。
C5：[Forensic Lab](https://efootball-lab.com/zh/stats/10)，属性表第10行；实际测试版本、样本及原始实验未取得。

| ID | 机制及条件 | 分类/状态 | 出处 |
|---|---|---|---|
| curl-003 | 弧线射门、弧线地传及高空传中读取弧度；普通直线射门、非弧线地传多数不读取 | 历史候选 | C1 Common questions |
| curl-004 | 弧线射门侧旋评分40/60/81/90/99/120对应5.75/5.9/7.2/7.8/8.0/8.4；单位未公布，不是实际横移距离 | 连续收益；>=60、>=90候选收益拐点；99非整体上限，120仅覆盖端点 | C1 In numbers / What a point buys |
| curl-005 | 约15米以上弧线传球，>=70允许额外朝目标弯曲，至99逐步增加；99为该局部机制候选上限，超99分支未详述 | 候选硬阈值及局部上限；读取属性类型未知 | C1 The maths |
| curl-006 | 长传动作选择>=81，精准传中技能时>=76，选择弧线版本；低于边界不满足该分支，其他前置条件及属性输入类型未知 | 候选硬阈值，不代表所有长传强制弯曲 | C1 The maths |
| curl-007 | 逆足精度低/中/高/极高分别扣24/17/10/3点；非百分比；技能与增能顺序未知 | 历史候选；两来源一致但独立性未知 | C1 The maths；C2 首表 |
| curl-008 | 定位球侧旋联合输入0.6×弧度+0.4×定位球，与定位球文件S6的反向权重冲突 | 冲突，不采纳 | C1 The maths；[定位球记录](set-piece-taking.md) |
| curl-009 | C5列80/90/93及侧向力公式，但缺原始数据及单位校验，不足以确认边界 | 证据不足 | C5 属性表 |

完整函数、动作ID、增能适用分支、Blitz Curler/Pinpoint Crossing技能细节及当前v6.2.0独立属性扫描尚缺。下一步查珠海技能原文、技能专项报告及独立实验；不将历史候选录入正式优化器。

## 2026-12-16 补充调查（researched）

C6：[Blitz Curler](https://efootballexplained.com/skills/blitz-curler/)，Android 11.1.1，How it works / Which stats it reads / In numbers；C7：[Pinpoint Crossing](https://efootballexplained.com/skills/pinpoint-crossing/)，同版本，How it works / Which stats it reads；C8：[21技能指南](https://efhub.com/articles/261017_3-17-october-2026-efootball-s-skill-mechanics-cracked-the-complete-guide)，2026-10-17，§19–20，Amadeusz转载wyzzzzzzz研究，实际版本及样本未知。均访问2026-12-16；独立性未确认。

| ID | 机制 | 分类及证据状态 | 出处 |
|---|---|---|---|
| curl-010 | 运动战传中局部弧度及空传各+5，增能后加入，弧度修正先于逆足扣减；弧度计算至120封顶 | 历史候选局部上限，不是整体属性上限 | C7 How it works / Which stats it reads |
| curl-011 | 长传/高空直塞弧线动作需弧度>=81，精准传中时>=76；距离前置条件因动作约26–30米而异 | 历史候选硬阈值，精确动作ID及输入修正顺序未知 | C7 When it applies |
| curl-012 | Blitz Curler上旋评分在距离<25米、力量>=80%时，弧度60/90/99/120对应1.17/1.92/2.00/2.17；增能仍有收益，最高逆足档扣3 | 历史候选连续收益，90后递减，120仅数据端点 | C6 Which stats it reads / In numbers |
| curl-013 | Blitz Curler发动需控制射门力量>=50%，另有脚、几何及动作条件；C8报告计划距离<=35米，不能等同距门线距离；无证据证明弧度90是发动条件 | 技能条件而非属性硬阈值；历史候选 | C6 When it applies；C8 §20 |
| curl-014 | Edged Crossing为专用轨迹分支，不能据此推断固定弧度加成；C8报告计划距离12–32米且踢球前球速<30km/h等条件 | 历史候选技能条件；弧度函数未知 | C8 §19 |

当前v6.2.0独立扫描、完整函数、动作ID及定位球权重冲突仍未解决。Forensic Lab的90必备建议不构成硬阈值证据。完成本轮调查不代表机制证实；不进入正式优化器。
