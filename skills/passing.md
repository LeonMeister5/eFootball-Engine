# passing / 技能机制

2026-12-20 第一轮筛查。证据：各行链接的 eFootball Explained 独立技能页面及其[目录](https://efootballexplained.com/skills/)。来源自述 Android 11.1.1 (2026-10) 代码审计；作者、样本量、独立复现、当前国际服版本适用性未知。每项稳定 ID 为 skill-<英文slug>-001；全部 partial / 历史候选。除明确补充细节的条目外，仅筛查摘要，未逐项核实完整公式。定位 Short version / How it works / When it applies；精确输入层、叠加、未列条件和上限一律未知，不进入正式优化器。中文名为辅助识别，英文为主。

| ID | 技能 | 条件与效果 | 来源 |
|---|---|---|---|
| skill-visionary-pass-001 | 灵犀传球 ST | 传球或传中打标签；标签存续期间同队接球控球+6（99封顶），下一次传射或头球准确性对应属性+6（增能后，无99封顶）；取最大技能加成。停球是否终止标签未知，不能保证停球后射门仍获益。 | [visionary-pass](https://efootballexplained.com/skills/visionary-pass/) |
| skill-low-lofted-pass-001 | 低空传球 | 非传中高传>30m降低计划最高点，50m起减0.8m，最低0.4m；>32m、非定位球、非门将队友、偏离球门方向≥10°且传球者及线路10m内无对手，可计划落在接球距离80–90%的低抛球。无准确性加成。 | [low-lofted-pass](https://efootballexplained.com/skills/low-lofted-pass/) |
| skill-outside-curler-001 | 外脚背弧线球 | 增加10–35m外脚背弧线传球（地面可至40m）、16–25m斜向传球及弧线射门；外脚背高球侧旋保留率由25%提高至30–50%（23–30m变化）。 | [outside-curler](https://efootballexplained.com/skills/outside-curler/) |
| skill-edged-crossing-001 | 急坠传中 ST | 12–32m传中、球速<30km/h时可用前旋传中，高度及速度误差减30%。 | [edged-crossing](https://efootballexplained.com/skills/edged-crossing/) |
| skill-no-look-pass-001 | 不看球员传球 | <13m近背向短传及近门射门解锁动作，无准确性提升。 | [no-look-pass](https://efootballexplained.com/skills/no-look-pass/) |
| skill-game-changing-pass-001 | 翻局助攻 ST | 下半场开球后平局或落后，地传、高传各+6，增能前99封顶。 | [game-changing-pass](https://efootballexplained.com/skills/game-changing-pass/) |
| skill-attack-trigger-001 | 进攻触发 ST | 持球时其余队友进攻意识+3，主要影响AI前插决策。 | [attack-trigger](https://efootballexplained.com/skills/attack-trigger/) |
| skill-attacking-surge-001 | 进攻提速 ST | 在对方半场且队友持球时自身速度、加速+3；自己持球失效。 | [attacking-surge](https://efootballexplained.com/skills/attacking-surge/) |
| skill-long-throw-001 | 长距离投掷 | 界外球力度>60%时距离上限25→32m，长掷速度提高，不读属性。 | [long-throw](https://efootballexplained.com/skills/long-throw/) |
| skill-surgical-assist-001 | Surgical Assist ST | 地面传球目标队友在进攻三区时地传、弧度+6；传球者所在位置不限。 | [surgical-assist](https://efootballexplained.com/skills/surgical-assist/) |
