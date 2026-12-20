# defending / 技能机制

2026-12-20 第一轮筛查。证据：各行链接的 eFootball Explained 独立技能页面及其[目录](https://efootballexplained.com/skills/)。来源自述 Android 11.1.1 (2026-10) 代码审计；作者、样本量、独立复现、当前国际服版本适用性未知。每项稳定 ID 为 skill-<英文slug>-001；全部 partial / 历史候选。除明确补充细节的条目外，仅筛查摘要，未逐项核实完整公式。定位 Short version / How it works / When it applies；精确输入层、叠加、未列条件和上限一律未知，不进入正式优化器。中文名为辅助识别，英文为主。

| ID | 技能 | 条件与效果 | 来源 |
|---|---|---|---|
| skill-interception-001 | 拦截 | 传给被盯防者时反应等待乘0.6；三类AI防守决策防守参与+5（局部99封顶），详见属性文件。 | [interception](https://efootballexplained.com/skills/interception/) |
| skill-man-marking-001 | 盯人 | AI盯人刷新防守意识+5，局部99封顶；不是所有防守+5，详见属性文件。 | [man-marking](https://efootballexplained.com/skills/man-marking/) |
| skill-track-back-001 | 回追 | 失去球权后5秒内AI压迫距离5→15m；局部防守参与修正见属性文件。 | [track-back](https://efootballexplained.com/skills/track-back/) |
| skill-blocker-001 | 封堵 | 封堵动作防守意识+5，可超过99；反弹较软，自动封堵位置角度筛选放宽。 | [blocker](https://efootballexplained.com/skills/blocker/) |
| skill-aerial-superiority-001 | 空中优势 | 争顶比较自身身体接触侧+5，对手有技能则抵消5；不提高跳高。 | [aerial-superiority](https://efootballexplained.com/skills/aerial-superiority/) |
| skill-sliding-tackle-001 | 滑铲 | 滑铲局部抢断+5，提高滑行速度及触球范围；本方禁区附近额外动作。 | [sliding-tackle](https://efootballexplained.com/skills/sliding-tackle/) |
| skill-long-reach-tackle-001 | 长腿拦截 ST | 解锁站立抢断动作，远伸脚抢断允许角度+5.6°、搜索评分+3（见抢断属性），非米数。 | [long-reach-tackle](https://efootballexplained.com/skills/long-reach-tackle/) |
| skill-power-tackle-001 | Power Tackle ST | 增加两种身体接触抢断，侧后方碰撞可使持球者倒地，不经过身体接触比较；不代表无犯规。 | [power-tackle](https://efootballexplained.com/skills/power-tackle/) |
| skill-acrobatic-clearance-001 | 杂技般解围 | 背后慢球、前方快球各两种特殊解围；脚跟绝技组合可脚跟解围。 | [acrobatic-clearance](https://efootballexplained.com/skills/acrobatic-clearance/) |
| skill-fortress-001 | 堡垒 ST | 下半场领先时防守意识、抢断、积极性、防守参与各+6，增能前99封顶。 | [fortress](https://efootballexplained.com/skills/fortress/) |
| skill-aerial-fort-001 | Aerial Fort ST | 高球阶段且球或自己在本方禁区时身体接触、跳跃各+4。 | [aerial-fort](https://efootballexplained.com/skills/aerial-fort/) |
| skill-shadow-hunt-001 | Shadow Hunt ST | CB/LB/RB/DMF追赶对方打身后球时速度、加速各+3。 | [shadow-hunt](https://efootballexplained.com/skills/shadow-hunt/) |
| skill-gamesmanship-001 | 蛊惑招 | 绊倒脚部距离判定7→11cm，裁判仍独立判罚，不等于必获任意球。 | [gamesmanship](https://efootballexplained.com/skills/gamesmanship/) |
