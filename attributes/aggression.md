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
