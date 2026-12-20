# goalkeeping-team / 技能机制

2026-12-20 第一轮筛查。证据：各行链接的 eFootball Explained 独立技能页面及其[目录](https://efootballexplained.com/skills/)。来源自述 Android 11.1.1 (2026-10) 代码审计；作者、样本量、独立复现、当前国际服版本适用性未知。每项稳定 ID 为 skill-<英文slug>-001；全部 partial / 历史候选。除明确补充细节的条目外，仅筛查摘要，未逐项核实完整公式。定位 Short version / How it works / When it applies；精确输入层、叠加、未列条件和上限一律未知，不进入正式优化器。中文名为辅助识别，英文为主。

| ID | 技能 | 条件与效果 | 来源 |
|---|---|---|---|
| skill-gk-penalty-saver-001 | 扑点球 | 点球扑救评分+5，扑救伸展约+2%，接近90以下的门将可减少0.037s时间偏移；具体分界待核。 | [gk-penalty-saver](https://efootballexplained.com/skills/gk-penalty-saver/) |
| skill-gk-low-punt-001 | 低空开球 | 普通手抛式脚踢球替换为低平轨迹，高空开球不变。 | [gk-low-punt](https://efootballexplained.com/skills/gk-low-punt/) |
| skill-gk-high-punt-001 | 高空开球 | 长高空开球落点约50→60m。 | [gk-high-punt](https://efootballexplained.com/skills/gk-high-punt/) |
| skill-gk-long-throw-001 | 门将长距离投掷 | 有目标手抛球30→50m，空地满力度30→40m。 | [gk-long-throw](https://efootballexplained.com/skills/gk-long-throw/) |
| skill-gk-directing-defence-001 | 门将防线指挥 ST | 本方球门线约34.5m内CB/LB/RB防守意识、积极性+2，增能前99封顶。 | [gk-directing-defence](https://efootballexplained.com/skills/gk-directing-defence/) |
| skill-gk-spirit-roar-001 | GK Spirit Roar ST | 下半场或加时领先时CB/LB/RB身体接触、跳跃、加速+2。 | [gk-spirit-roar](https://efootballexplained.com/skills/gk-spirit-roar/) |
| skill-captaincy-001 | 队长 | 仅佩戴袖标者生效，延迟疲劳AI降低跑动积极性的时点；不减体能消耗、不加面板。 | [captaincy](https://efootballexplained.com/skills/captaincy/) |
| skill-super-sub-001 | 超级候补 | 中场休息或之后替补登场，余下比赛25项属性+1；具体属性名单待核。 | [super-sub](https://efootballexplained.com/skills/super-sub/) |
| skill-fighting-spirit-001 | 战斗精神 | 受压迫时传射及头球准确性损失减20%，AI疲劳时维持积极性；不等于全属性+值。 | [fighting-spirit](https://efootballexplained.com/skills/fighting-spirit/) |
