# shooting / 技能机制

2026-12-20 第一轮筛查。证据：各行链接的 eFootball Explained 独立技能页面及其[目录](https://efootballexplained.com/skills/)。来源自述 Android 11.1.1 (2026-10) 代码审计；作者、样本量、独立复现、当前国际服版本适用性未知。每项稳定 ID 为 skill-<英文slug>-001；全部 partial / 历史候选。除明确补充细节的条目外，仅筛查摘要，未逐项核实完整公式。定位 Short version / How it works / When it applies；精确输入层、叠加、未列条件和上限一律未知，不进入正式优化器。中文名为辅助识别，英文为主。

| ID | 技能 | 条件与效果 | 来源 |
|---|---|---|---|
| skill-long-range-shooting-001 | 远射 | 禁区线外正脚背射门准确性射门+5，普通远射不额外增加球速。 | [long-range-shooting](https://efootballexplained.com/skills/long-range-shooting/) |
| skill-long-range-curler-001 | 远距离弧线球 | 控制射门球速额外最多约3km/h（受脚下力量影响），起射较低；弧线射门准确性+5，高速时专用动作。 | [long-range-curler](https://efootballexplained.com/skills/long-range-curler/) |
| skill-blitz-curler-001 | 金色弧线 ST | 控制射门力度≥50%时替换为高速高起射上旋弧线球；使用较强射门的方向误差，不增加射门属性。 | [blitz-curler](https://efootballexplained.com/skills/blitz-curler/) |
| skill-knuckle-shot-001 | 无旋球射门 | 惊艳射门力度50–65%且球近静止，准确性射门+5；实际无旋轨迹效果未证实。 | [knuckle-shot](https://efootballexplained.com/skills/knuckle-shot/) |
| skill-dipping-shot-001 | 落叶球射门 | 惯用脚惊艳射门20–50%力度，起射更陡、可能强上旋，射门+5；特定任意球也有上旋。 | [dipping-shot](https://efootballexplained.com/skills/dipping-shot/) |
| skill-rising-shot-001 | 上升射门 | 惯用脚干净触球惊艳射门65–95%力度，准确性射门+5；该报告未发现额外飞行变化。 | [rising-shot](https://efootballexplained.com/skills/rising-shot/) |
| skill-low-screamer-001 | 略地瞬击 ST | 惯用脚惊艳射门<50%力度，内部力度增加20个百分点候选（精确表达待复核），限速前球速约增3–15km/h。 | [low-screamer](https://efootballexplained.com/skills/low-screamer/) |
| skill-snap-strike-001 | Snap Strike ST | 惊艳射门准备时间减少约0.07–0.11s，射门属性决定档位，具体分界待核。 | [snap-strike](https://efootballexplained.com/skills/snap-strike/) |
| skill-first-time-shot-001 | 一脚射门 | 不停球脚下射门来球速度惩罚输入乘0.9，改善误差及失误；无射门+值、无新动画。 | [first-time-shot](https://efootballexplained.com/skills/first-time-shot/) |
| skill-acrobatic-finishing-001 | 杂技般进球 | 杂技射门准确性+5、较低起射、减少失误，高速来球时提高球速上限；增加特殊动作机会及两种动画。 | [acrobatic-finishing](https://efootballexplained.com/skills/acrobatic-finishing/) |
| skill-phenomenal-finishing-001 | 无定型射门 ST | 不利姿态射门准确性+7，降低球速损失及失误；失误改善覆盖部分头球，不等于所有射门+7。 | [phenomenal-finishing](https://efootballexplained.com/skills/phenomenal-finishing/) |
| skill-bullet-header-001 | 炮弹式头球 ST | 头球射门球速上限+4km/h，减轻转身及不利姿态误差，受挑战时失误概率约减半；不增加争顶能力。 | [bullet-header](https://efootballexplained.com/skills/bullet-header/) |
| skill-penalty-specialist-001 | 点球专家 | 历史移动端代码中点球不使用该技能所修正的随机偏差；不能据此推广其他平台。 | [penalty-specialist](https://efootballexplained.com/skills/penalty-specialist/) |
| skill-willpower-001 | Willpower ST | 每次射门累计射门和脚下力量各+1，最多+8，增能前99封顶。 | [willpower](https://efootballexplained.com/skills/willpower/) |
