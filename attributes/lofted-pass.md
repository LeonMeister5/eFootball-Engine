# 空中传球 / Lofted Pass

- 稳定属性 ID：lofted-pass
- 目标版本：v6.2.0（2026-12-15）
- 研究状态：第一轮证据筛查；未完成当前版本验证

## 独立结论

| 结论 ID | 类型 | 内容 | 出处 | 状态 |
|---|---|---|---|---|
| lofted-pass-001 | 作用 | 空中传球准确性涉及 q。 | [P](../evidence/first-pass-2026-12-15.md#p) | 逆向报告待复核 |
| lofted-pass-002 | 断点 | 报告称 q 在60、90分段。 | [P](../evidence/first-pass-2026-12-15.md#p) | 候选断点 |

## 阈值与收益模型

传中与普通高球具体分支待查。

本轮未录入可直接供优化器使用的数值函数。来源发表日期不等同于实际测试版本；除官方注明版本外均待确认。候选断点不是正式推荐目标。

## 2026-12-16 深度调查（部分完成）

证据 LP-E1：[eFootball Explained — Lofted Pass](https://efootballexplained.com/stats/lop/)，作者个人姓名、发布日期、样本量未知；页面自述 Android 11.1.1（2026-10）代码审计，访问 2026-12-16。不是独立实测，也未证明与国际服 v6.2.0 等价。

| ID | 机制与候选分类 | 条件及边界 | 定位 |
|---|---|---|---|
| lofted-pass-003 | 连续准确性收益、60/90拐点 | 常规非射门非头球高球；评分增量分段，完整函数未知；90非上限 | LP-E1 What a point buys |
| lofted-pass-004 | 硬阈值 >=85 | 卡片值（技能及增能前）；两种动作分别要求距离>24m且正前方25度以内，或朝向偏差60–157度且有队友；动作ID未知 | LP-E1 The maths, Step |
| lofted-pass-005 | 局部收益上限约104 | 传球速度附加误差消失，精确比较符及输入类型未知；不代表总误差消失 | LP-E1 How it works |
| lofted-pass-006 | 连续轨迹收益 | 计划最高点随属性提高而降低；距离、方向和技能共同修正；完整函数未知 | LP-E1 The maths, flight |
| lofted-pass-007 | AI决策局部上限 | 传中倾向及转移球约90封顶；持球者触发队友前插距离约95封顶，Weighted Pass 据报有加成；不可当作玩家手动传球收益 | LP-E1 The maths, Computer decisions |
| lofted-pass-008 | 条件修正 | 传中弧线另读弧度；定位球随机误差另读定位球；全手动传球据报免随机失误，适用范围待复核 | LP-E1 Common questions / The maths |

以上均为历史逆向候选。80 km/h、静止、惯用脚、无压迫条件下，报告给出85时平均偏角1.84度、99时1.31度；不能推广至所有传中。未取得完整函数，禁止进入正式优化器。

证据 LP-E2：[科乐美 v6.2.0 公告](https://www.konami.com/efootball/en-us/topic/news/6188)，2026-12-03，官方版本背景；不证明上述函数仍有效。 [v6.0.0 版本说明](https://www.konami.com/efootball/en-us/page/v6/versioninfo_v6-00) 的 Heading/Offense 条目表明头球高传轨迹及接应跑动曾调整，应与脚下高传分开研究。

下一步：补查珠海高传/逆足原文、独立属性扫描、85两侧动作验证、104精确边界及当前版本复测。状态 partial。

## 2026-12-16 补充调查

- LP-E3：Amadeusz，[Passing and Finishing](https://efhub.com/articles/261019_3-passing-and-finishing-the-threshold-is-90-for-both)，2026-10-19，Accuracy Coefficient q: Low Pass and Lofted Pass。原文明确两项传球属性的60/90为收益拐点，公式在图片中，未读取图片数值。AI辅助分析，测试版本、平台、样本量未知；与 LP-E1 一致但独立性未知。
- LP-E4：Amadeusz，[Weak Foot Effects](https://efhub.com/articles/261019_1-weak-foot-effects-fully-revealed)，2026-10-19，首张表及 Interpretation。普通逆足传射扣减15/11/7/3，惊艳传射扣减25/17/10/3（低至极高）。作者报告游戏内验证，但具体版本、样本量及高传单独扫描未知。
- LP-E5：[科乐美移动端 v6.2.0](https://www.konami.com/efootball/zh-tw/topic/news/6189)，2026-12-03，游戏修正和调整；未列明高传函数变化，不证明历史函数有效。
- LP-E6：[Forensic Lab](https://efootball-lab.com/us/stats/6)，访问2026-12-16，In-Match Performance Tiers / Non-Dominant Leg Modifiers。提出78/86/92目标及百分比逆足修正，与 LP-E4 固定扣减模型不一致；缺少可定位原始测试，暂不采纳为硬阈值或公式。

| ID | 类型 | 结论 | 证据 | 状态 |
|---|---|---|---|---|
| lofted-pass-009 | 收益拐点 | 60、90；输入为传球属性，修正顺序未知；完整 q 函数未知 | LP-E3 | 历史候选 |
| lofted-pass-010 | 条件修正 | 逆足普通/惊艳传球分别扣减上述固定点数；与其他修正叠加及下界未知 | LP-E4 | 历史候选，LP-E6 冲突 |

本轮调查完成（researched），并非当前版本验证。缺口：公式图片、独立高传属性扫描、85动作ID、104精确边界、逆足冲突及 v6.2.0 复测。候选不进入优化器。
