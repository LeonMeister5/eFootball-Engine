# 头球 / Heading

- 稳定属性 ID：heading
- 目标版本：v6.2.0（2026-12-15）
- 研究状态：第一轮证据筛查；未完成当前版本验证

## 独立结论

| 结论 ID | 类型 | 内容 | 出处 | 状态 |
|---|---|---|---|---|
| heading-001 | 作用 | 头球准确性涉及 q。 | [P](../evidence/first-pass-2026-12-15.md#p) | 逆向报告待复核 |
| heading-002 | 断点 | 报告称60、90为分段边界。 | [P](../evidence/first-pass-2026-12-15.md#p) | 候选断点 |
| heading-003 | 待查 | 另有与射门差值10有关的条件，但缺动作上下文，不采用。 | [H](../evidence/first-pass-2026-12-15.md#h) | 证据不足 |

## 阈值与收益模型

头球命中和争顶触及是不同问题。

本轮未录入可直接供优化器使用的数值函数。来源发表日期不等同于实际测试版本；除官方注明版本外均待确认。候选断点不是正式推荐目标。

## 2026-12-16 深度调查

目标 v6.2.0；以下均为历史候选，非当前实测。保留上方初筛。

| ID | 类型 | 条件与结果 | 来源 |
|---|---|---|---|
| heading-004 | benefit_breakpoint | 输入头球评分属性，>=60 斜率增大，>=90 斜率减小；完整映射未知 | H1,H3 |
| heading-005 | hard_threshold | 卡片值>=86，特定锐角头球优先尝试另一动画；并非提高极速；H3称不计教练及增能 | H1,H3 |
| heading-006 | 连续收益 | 主要强力头球动画速度增量在90/99/120分别8.1/10/15.2 km/h；普通动画约七成 | H1 |
| heading-007 | 候选局部饱和 | 14米静止无压迫误差99至120仍由1.94降至1.90度；不能将99认定为严格上限 | H1 |
| heading-008 | 联合判定 | 目标距离<8米，头球-射门>10或有头球技能时优先头球；输入修正顺序待核实 | H1,H2 |
| heading-009 | 联合误差 | D=双方头球差+弹跳差+身体接触差+身高差(cm)/2+技能修正；报告称有效区间-30至30，影响对抗后偏差而非争顶胜负；空中优势修正报告为5，其他技能及溢出顺序未知 | H1,H4 |
| heading-010 | 技能交互 | 头球技能仅在攻门计算局部+5，非传球或解围；不增加跳高；不适用于裸卡86判定 | H2,H3 |
| heading-011 | 条件性AI分支 | H2称190–194cm时头球卡值>=81或技能可满足空中目标条件；低于190cm时>=75或技能且满足跳跃触及条件；195cm以上另有分支。非玩家争顶胜率阈值 | H2 |

### 证据索引（访问2026-12-16）
- H1: [eFootball Explained / Heading](https://efootballexplained.com/stats/head/)，What a point buys / In numbers / The maths；作者未核实，逆向审计自报 Android 11.1.1，2026-10，样本量及实际测试日未知。
- H2: [Heading skill](https://efootballexplained.com/skills/heading/)，When it applies / Which stats it reads / The maths；同一来源及版本，不算独立复现。
- H3: [wyzzzzzzz 研究译文](https://www.reddit.com/r/Amadeusz/comments/1xkwkrb/how_exactly_do_the_heading_stat_and_the_heading/)，2026-11-01，Part 1 / TL;DR；非珠海本人，实际版本、公式图片、样本未知。
- H4: [Forensic Lab](https://efootball-lab.com/en/articles/heading-stat-and-skill-mechanics)，Group C / methodology；版本、原始数据及与H1/H3独立性未知，不作独立验证。
- H5: [科乐美移动端公告](https://www.konami.com/efootball/zh-cn/topic/news/6189)，2026-12-03，v6.2.0；仅确认版本背景，不证明上述数字。

缺口：当前版本属性扫描、完整评分函数、动画ID、技能修正独立复现、珠海本人原文及原始实验数据。未找到严格整体收益上限。H1摘要称99停止改善但其数据仍有微小改善，保留内部冲突。不向正式优化器输出参数。调查状态 researched（不等于验证）。
