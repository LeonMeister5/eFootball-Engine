# 技能机制 / Skill mechanics

[五个追加技能位的选择规则](../docs/AGENT-ARCHITECTURE.md) · [属性联动示例](../engine/README.md)

目标：国际服当前版本。以下第一批资料访问于 2026-12-20，来源均为 eFootball Explained 自述 Android 11.1.1（2026-10）代码审计；作者个人身份、原始代码、独立样本和当前版本复测未知。全部为历史候选，不进入正式优化器。每行独立 claim ID；证据链接及章节见下。数值为机制输入或条件，不是球员全局面板加成。

| ID | 技能 | 机制及适用条件 | 证据 |
|---|---|---|---|
| TP-001 | 直传球 Through Passing | 地面/空中直塞的准确性输入分别为地传/高传+5，增能后加，99以上仍有效；普通传球不享受。 | E1 How it works |
| TP-002 | 同上 | 辅助地面直塞计划速度约+1–3%；高球计划最高点下降；不缩短出脚时间。 | E1 Common questions / Which stats |
| TP-003 | 同上 | 辅助目标搜索增加两类候选：距离≥22m的拦截判断、20–55m的侧向绕防守者目标；不等于必穿透。14–25m高直塞可解锁特殊动作，需球受控或球速<30km/h、惯用脚或最高逆足精度，另有飞行时间限制。 | E1 When it applies |
| OTP-001 | 一脚传球 One-touch Pass | 不停球脚下传球、传中、解围的来球速度惩罚输入乘0.9；不是地传+10。头球及射门不适用。 | E2 How it works |
| OTP-002 | 同上 | 一脚地传开始离地的来球速度容忍量额外+2.5km/h；一种失误概率降低，部分分支要求球高约>0.33m及特定触球动作。无出脚加速或新动画。 | E2 When it applies / The maths |
| OTP-003 | 同上 | CPU选择一脚传球时地传评价输入+20、考虑距离约+2m；不属于玩家手动传球准确性。 | E2 The maths |
| PC-001 | 精准传中 Pinpoint Crossing | 运动战传中准确性输入+5（高传传中读高传；地面传中读哪项未知）；弧度输入另+5，上限120；增能计入。 | E3 The maths |
| PC-002 | 同上 | 部分26–30m以上高球/高直塞弧线版本所需弧度由81降至76；向禁区侧向15–75°高传可选外脚背动作，距离≤40m，部分传中≤55m。 | E3 When it applies |
| PC-003 | 同上 | CPU边路传中决策候选概率额外+40个百分点，情境修正后上限100%；非手动传中成功率。 | E3 The maths |
| WP-001 | 加重传球 Weighted Pass | 不增加准确性。非传中高球/高直塞距离>45m（某类>55m）、球员速度<22km/h、目标满足对方阵型参考线条件，才可选特殊回旋动作；参考线具体端点未知。 | E4 When it applies |
| WP-002 | 同上 | 特殊动作后旋参数8（普通1；某类45–60m降至6.5）；与低空传球并存时特定地传动作后旋3.5。接球和弹跳实际收益未知。 | E4 The maths |
| WP-003 | 同上 | 持球时队友AI主前插距离读取卡片高传+10，原75–95区间移至65–85，最大距离增量18m；不是实际传球属性提升。 | E4 The maths |
| HD-001 | 头球 Heading | 头球射门准确性及球速上限输入头球+5，增能后加；头球传球、解围、跳高和争顶判定不获此加成。 | E5 How it works / Common questions |
| HD-002 | 同上 | 符合条件的普通头球射门（约5–12m、力度<95%、朝向及瞄准限制）向下头球概率20%→40%；目标<8m优先头球；特定低球动作要求球速≥65km/h、球高约低于180cm球员的0.56m并随身高缩放。 | E5 When it applies |
| CSC-001 | 吊射控制 Chip Shot Control | 吊射准确性输入射门+5；跑动造成的起射角损失开始速度11→16km/h，特殊动画下22km/h以上平均损失15%（普通30%）；若回退普通动画仍可能损失30%。速度指球员实际跑速。 | E6 The maths / In numbers |
| PP-001 | Phenomenal Pass（ST） | 仅特定不利触球姿态的传球准确性+6；原速度损失乘0.45–0.70；部分接触类型速度质量保留80%而非30%，某类失误概率相对降低60%。具体姿态ID未知。 | E7 How it works |
| PP-002 | 同上 | 不利姿态12–30m高直塞可选特殊动作，惯用脚或最高逆足精度；普通平衡传球不受益。 | E7 When it applies |

## 数值样例（历史来源图表，不是实测成功率）

| 场景 | 属性 | 无技能 | 有技能 | 单位 |
|---|---:|---:|---:|---|
| 70km/h地面直塞 E1 | 60 | 3.00 | 2.44 | 平均偏角° |
| 同上 | 80 | 1.08 | 0.84 | 平均偏角° |
| 同上 | 99 | 0.59 | 0.55 | 平均偏角° |
| 80km/h高传中 E3 | 60 | 4.86 | 4.13 | 平均偏角° |
| 同上 | 80 | 2.20 | 1.75 | 平均偏角° |
| 同上 | 99 | 1.25 | 1.18 | 平均偏角° |
| 传中弧线系数 E3 | 80 | 40.8 | 52.1 | 内部百分比刻度 |
| 一脚地传额外来球速度容忍 E2 | 80 | 2.3 | 4.8 | km/h |
| 头球射门准确评分 E5 | 80 | 0.63 | 0.77 | 内部评分 |

E1/E3 偏角条件：惯用脚、无压力；不得推广至全部比赛情境。评分不等于进球概率。传球低值区的收益更明显，但技能不能消除基础属性差距。

## 叠加与冲突

- STACK-001：E1/E3/E7 的传球准确性加成取最大适用值，不相加；普通+5，Phenomenal Pass 特定姿态+6，Visionary Pass +6。E1 另提到+7分支但未明确对应技能，保留未知。精准传中的弧度修正及一脚传球来球惩罚属于独立机制，不直接当成同一属性加成。
- STACK-002：E5/E6 的头球/吊射准确性+5与队友 Visionary Pass +6 不相加；吊射与 Phenomenal Finishing +7 取较大值。动作与轨迹效果需另行判定。
- 智能花式模式下 Double Touch / Marseille Turn / Scissors Feint 的输入竞争属于待研究项；不得预设精确角度或认为无技能必然不触发基础动作。

## 证据索引

以下每项 source_type=第三方逆向报告；published_date=null，tested_date=2026-10（仅月），game_version=11.1.1，platform=Android，sample_size=null，access_date=2026-12-20，confidence=历史候选，独立性未知。章节见表，图表见 In numbers。

- E1 [Through Passing](https://efootballexplained.com/skills/through-passing/)
- E2 [One-touch Pass](https://efootballexplained.com/skills/one-touch-pass/)
- E3 [Pinpoint Crossing](https://efootballexplained.com/skills/pinpoint-crossing/)
- E4 [Weighted Pass](https://efootballexplained.com/skills/weighted-pass/)
- E5 [Heading](https://efootballexplained.com/skills/heading/)
- E6 [Chip Shot Control](https://efootballexplained.com/skills/chip-shot-control/)
- E7 [Phenomenal Pass](https://efootballexplained.com/skills/phenomenal-pass/)

## 后续研究

本批7项为 partial，未完成独立验证。后续按技能独立ID扩展普通技能与ST技能：优先射门、盘带动作及智能模式冲突，再防守、门将、其余传球和特殊技能。每项记录触发条件、作用对象、数值、单位、输入层、上限、叠加、AI/手动区别、反例、版本、证据与验证状态；不将技能评价写成固定全局权重。角色评价应按实际动作频率、队友接应及操作冲突计算边际价值。参见 [证据规范](../evidence/README.md) 与 [属性索引](../attributes/README.md)。

## 全目录覆盖（2026-12-20）

来源目录的68项已发行技能均已有独立记录（首批7项在本页，其余61项如下）。覆盖是第一轮筛查，不代表深度调查完成或当前版本验证。下一步按技能逐条补足完整条件、公式、叠加与独立证据，优先有争议及常用技能。

| 文件 | 新增技能数 |
|---|---:|
| [盘带与花式](dribbling.md) | 15 |
| [射门](shooting.md) | 14 |
| [传球](passing.md) | 10 |
| [防守](defending.md) | 13 |
| [门将与团队](goalkeeping-team.md) | 9 |

来源目录另有6项未发行代码占位（Spring Cut、Thames、Nile、Amazon、Congo、Indus）；状态与当前发行情况需官方/卡库核对，不纳入68项或现役评价。另需核对最新官方技能列表是否有目录未覆盖的新技能。AI playing styles、教练连携、位置风格不属于本次球员技能清单。
