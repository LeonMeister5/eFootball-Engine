# 抢断 / Tackling

- 稳定属性 ID：tackling
- 目标版本：v6.2.0（2026-12-15）
- 研究状态：第一轮证据筛查；未完成当前版本验证

## 独立结论

| 结论 ID | 类型 | 内容 | 出处 | 状态 |
|---|---|---|---|---|
| tackling-001 | 作用 | 抢球能力为待核实的基础定义；官方6.0调整抢断动作和球的去向，但未公布该数值公式。 | [K6](../evidence/first-pass-2026-12-15.md#k6) | 机制背景，非属性因果证据 |

## 阈值与收益模型

成功率、距离、动作选择和犯规阈值均未知。

本轮未录入可直接供优化器使用的数值函数。来源发表日期不等同于实际测试版本；除官方注明版本外均待确认。候选断点不是正式推荐目标。


## 2026-12-17 深度调查（partial）

证据 A：eFootball Explained，[Tackling](https://efootballexplained.com/stats/tack/)，章节 Step、In numbers、The maths；Android 11.1.1，2026-10，作者自述代码审计，样本量、具体测试日和函数符号未知。以下均为历史候选，非 v6.2.0 实测。证据 B：Amadeusz，[Player Skills Master Table](https://efhub.com/articles/261114_6-player-skills-master-table)，2026-11-14，Defending 表 Sliding Tackle 行，实际测试版本未知。证据 C：Amadeusz，[Yellow Cards](https://efhub.com/articles/261117_2-avoid-needless-yellow-cards-they-come-with-a-debuff)，2026-11-17，三项效果，版本未知。证据 D：科乐美 [v6.2.0](https://www.konami.com/efootball/zh-tw/topic/news/6189)，2026-12-03，移动端更新公告；版本背景而非属性验证。访问日期均为2026-12-17。

| ID | 机制 | 数值、条件及分类 | 证据 / 状态 |
|---|---|---|---|
| tackling-002 | 铲球速度 | 有效输入>=60、70、85、100，倍率依次由0.93变为0.97、1、1.05、1.10；离散档位候选，100为该档位局部上限候选 | A Step/In numbers；历史未复核 |
| tackling-003 | 抢断计时 | >=65、85，约0.41→0.37→0.33秒；85为该计时局部上限候选，具体动作未知；另有75的一周期变化，含义未知 | A Step/The maths；历史未复核 |
| tackling-004 | 铲球触及评分 | 低于22 km/h接近速度时，属性60/85/99/120对应2.2/3.2/4.0/4.7；单位未知；速度22起固定部分衰减，33归零；非实际米数 | A In numbers/How it works；历史未复核 |
| tackling-005 | 站立抢断 | 特定伸脚动作角度40/99/120对应0/11.25/15度；距离含平方项，22 km/h起衰减，30时剩五分之一；完整函数未知 | A The maths；历史未复核 |
| tackling-006 | 接触误差 | 40–120区间候选归一化误差 (120-T)/80，120为局部零误差端点，超范围行为未知 | A The maths；由文字推导，历史候选 |
| tackling-007 | 对方最后触球后的停球 | 抢断决定触球推出量，控球仍决定可干净处理的来球速度；公式未知 | A The maths；历史未复核 |
| tackling-008 | 封堵反弹 | 低抢断额外保留球速比例候选 0.15*(120-T)/80（40–120），基础比例0.5–1；不是封堵成功率 | A The maths；历史候选 |
| tackling-009 | 飞身铲球技能 | 局部T+5；速度档位对应原输入55/65/80/95；B称相关转换120饱和，不能推广到全属性 | A/B；来源独立性未知 |
| tackling-010 | 黄牌条件 | 自动抢断距离判定4.8→4.0米，破坏者背后尝试角度135→105度；不是抢断属性阈值 | C；版本未知候选 |

T表示机制读取的属性输入，教练、状态、增能顺序未核实。未发现可确认的属性整体上限或严格连续收益拐点。A未发现抢断与对手盘带属性直接比较的分支，不等于对抗结果不受对手属性影响。85为来源培养建议，不是全局最优值。

冲突线索：[Forensic Lab](https://efootball-lab.com/en/stats/12) 提出犯规概率模型及80/90/95目标，实际版本、样本和公式验证不足；暂不采纳。待补长距离抢断、Power Tackle、Fortress技能原文、珠海专项实验、当前版独立扫描、犯规概率及动作ID。无正式优化器参数。


## 2026-12-17 补充调查（researched）

证据 E/F/G：eFootball Explained 自述代码审计，Android 11.1.1（2026-10），实际测试日、样本量、函数符号未知；访问2026-12-17。E [Long-reach Tackle](https://efootballexplained.com/skills/long-reach-tackle/)（How it works / In numbers / The maths）；F [Power Tackle](https://efootballexplained.com/skills/power-tackle/)（When it applies / Which stats it reads / The maths）；G [Fortress](https://efootballexplained.com/skills/fortress/)（How it works / The maths）。H [Amadeusz 社区新技能清单](https://www.reddit.com/r/Amadeusz/comments/1ylh2g4/full_list_of_all_new_player_skills_added_to_the/)（2026-12-15，Power Tackle 行，检索摘要仅作发布线索，不作为数值证据）。I [官方 v6.2.0 PC 公告](https://www.konami.com/efootball/en/topic/news/6187)（2026-12-03，游戏调整章节，版本背景）。

| ID | 机制 | 条件及候选结论 | 证据/状态 |
|---|---|---|---|
| tackling-011 | 长距离抢断技能 | 特定伸脚动作角度固定增加约5.6度、搜索评分增加3（非米）；读取含增能的抢断；不是全局属性加成 | E，历史候选 |
| tackling-012 | 动作选择 | 技能允许至少一种额外站立抢断动作，另两种有条件；特定正面60度限制被跳过，涉及积极性；动作ID未知 | E，历史候选 |
| tackling-013 | 强力抢断 | 两种专属身体抢断动作，搜索评分额外+2；抢断40至99贡献约1，99至120再增0.33；速度22 km/h起衰减，30及以上剩1/5；单位未知 | F，历史候选 |
| tackling-014 | 强力抢断反应 | 特定侧后方完整接触及动作状态可使持球者倒地，不读取抢断者身体接触或持球者平衡；不保证抢球成功或免犯规 | F，历史候选 |
| tackling-015 | Fortress | 下半场及加时领先时四项防守属性各+6，先于99截断和增能；设X为其他比赛修正后、增能前输入，技能增量候选 min(6,max(0,99-X))；X<=93全额，94–98部分，>=99无增量；不是抢断整体上限 | G，历史候选 |

E 的伸脚搜索评分与 A 的站立抢断距离平方描述不能直接合并：可能是不同计算阶段或动作族，缺少函数映射。F 的倒地规则有未识别动作状态和例外；犯规概率仍未知。G 的99截断与飞身铲球局部+5不应混同，叠加顺序仍需验证。官方12月3日公告不验证上述数值。未取得当前v6.2.0独立扫描、珠海专项原始实验、动作ID、完整距离及犯规函数；来源独立性未知。无正式优化器参数。按本轮调查完成定义标记 researched，保留全部旧记录。
