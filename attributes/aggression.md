# 积极性 / Aggression

- 稳定属性 ID：aggression
- 目标版本：v6.2.0（2026-12-15）
- 研究状态：第一轮证据筛查；未完成当前版本验证

## 独立结论

| 结论 ID | 类型 | 内容 | 出处 | 状态 |
|---|---|---|---|---|
| — | — | 尚未取得足够可靠证据 | — | 未知 |

## 阈值与收益模型

暂缺可靠属性因果资料；不可把积极性直接等同于压迫频率。

本轮未录入可直接供优化器使用的数值函数。来源发表日期不等同于实际测试版本；除官方注明版本外均待确认。候选断点不是正式推荐目标。

## 深度调查 2026-12-17（partial）

证据 A1：eFootball Explained, Aggression，https://efootballexplained.com/stats/aggr/ ，章节 What a point buys / The maths / Common questions；Android 11.1.1，2026-10；访问 2026-12-17；作者报告代码审计，原始函数、样本数及实际测试日期未知。以下均为历史候选，非当前版本确认。

| ID | 机制 | 边界与条件 | 状态 |
|---|---|---|---|
| AGR-01 | 特定远距离抢断启动范围，手控及AI | 输入不含增能；A≤60 为2m，60<A<95 近似线性，A≥95 为5m；60收益拐点、95局部收益上限 | A1 候选 |
| AGR-02 | 额外抢断动作的球与持球者间距门槛 | 含增能；A=40/99/110 对应约1.2/0.2/0m；110仅近零测试点，严格上限未知 | A1 候选 |
| AGR-03 | AI切换盯人模式的距离 | 含增能；50/99/120 对应10/4/1m；仅非手控，函数及上限未知 | A1 候选 |
| AGR-04 | AI压迫速度 | 手控防守指令是否共享效果未确认；公式未知 | A1 候选 |
| AGR-05 | 犯规及抢断成功 | 报告未发现直接读取积极性；间接犯规影响未测 | A1 候选、与A2冲突 |

AGR-01 推导近似式（非原始函数）：R=2+3*clamp((A-60)/35,0,1) 米。每点约0.0857m。不可等同于实际腿部触及距离或AI压迫半径。

证据 A2：Forensic Lab, Aggression，https://efootball-lab.com/en/stats/13 ，Hard Engine Mechanics / Mathematical formula；访问2026-12-17，版本、样本、原始代码未知。其85–88对应2.8m及90以上犯规说法与A1冲突；其自身公式在88给出7.48m，与2.8m描述不一致。可能混合不同机制，暂不采纳。

证据 A3：Amadeusz，2026-11-17，https://efhub.com/articles/261117_2-avoid-needless-yellow-cards-they-come-with-a-debuff ，首项及Destroyer段；黄牌改变自动抢断距离和风格角度，不直接修改属性。版本、样本未知；不能当作AGR-01复测。
证据 A4：Amadeusz，2026-11-20，https://efhub.com/zh/articles/261120_3-give-everyone-track-back-and-wreak-havoc ，回防技能段；压迫距离与防守参与度及回防技能相关，不可混为积极性。版本、样本未知。
证据 A5：Konami，2026-12-03，https://www.konami.com/efootball/zh-tw/topic/news/6189 ，v6.2.0移动端公告；确认目标版本发布，不验证上述数值。
证据 A6：wyzzzzzzz，2026-11-14，https://efhub.com/articles/261114_6-player-skills-master-table ，In-Match Attributes / Fortress；领先且下半场或加时，积极性等四项+6，普通比赛属性层99截断、增能另算；版本及样本未知，候选 AGR-06。

缺口：当前版独立扫描、珠海积极性专项原文、AGR-02/03完整函数、AGR-04手控分支、技能与AGR-01输入顺序；下轮优先复核 Long-reach Tackle 与 GK Directing Defence。无数值进入正式优化器。

## 深度调查补充 2026-12-17（researched）

| ID | 机制 | 条件及边界 | 状态 |
|---|---|---|---|
| AGR-07 | 长距离抢断技能绕过动作变体限制 | 无技能时目标在朝向60°范围内，积极性参与某类动作变体选择；有技能跳过该限制。含增能；具体属性边界及比较符未知。不可推断AGR-01启动距离上限被解除 | A7 历史候选 |
| AGR-08 | 门将指挥防守局部属性修正 | 门将拥有技能，队友阵型位置CB/LB/RB，距己方球门线纵向约34.5m以内；手控及AI均适用，无比分时间条件。积极性及防守意识各+2，增能前99截断 | A8 历史候选 |
| AGR-09 | 防守连携战术 | Klopp双破坏者CMF，参与中场压迫时抢断与积极性提升；具体增量、持续时间、叠加顺序未知 | A9 版本不明候选 |

A7：eFootball Explained, Long-reach Tackle，https://efootballexplained.com/skills/long-reach-tackle/ ，When it applies / Aggression decides if it happens / Booster points per stat；Android 11.1.1（2026-10），访问2026-12-17；作者代码审计报告，原始函数及样本未知。技能的抢断评分和角度增益不等同于积极性加成。

A8：eFootball Explained, GK Directing Defence，https://efootballexplained.com/skills/gk-directing-defence/ ，When it applies / Aggression raised by the skill / The maths；同版本及访问日期，原始函数及样本未知。设A为其他比赛修正后、增能前属性，B为增能，I为技能条件是否成立（0/1），候选式 min(99,A+2I)+B；A≤97完整+2，98仅+1，≥99无增益。97为完整收益末端，99为技能局部收益上限，不是积极性全局上限。与Fortress等技能叠加仍受共同99截断；AGR-01是否读取该技能修正尚未直接确认。

A9：Amadeusz，2026-10-17，The First Defensive Link-up Play: How Does It Perform?，https://efhub.com/articles/261017_1-the-first-defensive-link-up-play-how-does-it-perform ，Jürgen Klopp / My impressions；访问2026-12-17，实际测试版本及样本未知。作者主观比赛观察不构成属性独立扫描。

A10：Konami，2026-12-03，https://www.konami.com/efootball/zh-cn/topic/news/6189 ，移动端游戏修正和调整；确认v6.2.0发布，不能证明历史积极性参数继续有效。

完成本轮调查，保留缺口：当前版独立复测、珠海积极性单变量专项实验、AGR-02/03完整函数、AGR-04手控分支、AGR-07属性边界、AGR-08与AGR-01输入映射、AGR-09具体增量。未发现足够证据支持90以上直接增加犯规的说法，保留A2冲突。所有数值仍不进入正式优化器。
