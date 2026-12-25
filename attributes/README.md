# 26 项属性

点击属性查看数值、条件和原始出处。 [版本对照](../docs/VERSION-PATTERN.md)

| 属性 | 作用 |
|---|---|
| [进攻意识 · Offensive Awareness](offensive-awareness.md) | 进攻意识影响 AI 队友何时有资格跑位、攻守转换时目标位置的移动，以及部分无球跑动的加速。 |
| [控球 · Ball Control](ball-control.md) | 决定接球时能否把球停稳、第一脚把球推多远，也影响假动作触球。普通带球不读控球。 |
| [盘球 · Dribbling](dribbling.md) | 盘球与速度共同决定带球极速。盘球还缩短带球规划等待，加快假动作，并参与背后抢断规避。 |
| [紧密控球 · Tight Possession](tight-possession.md) | 紧密控球缩短连续触球的最短间隔，也影响部分转向动画。带球极速由速度和盘球决定。 |
| [地面传球 · Low Pass](low-pass.md) | 地面传球影响运动战短传和地面直塞的方向误差，以及辅助传球的计划到达速度。 |
| [空中传球 · Lofted Pass](lofted-pass.md) | 空中传球影响长传、传中和解围的精度，也影响弧线最高点、AI 传中选择和队友前插距离。 |
| [射门 · Finishing](finishing.md) | 射门降低脚射大幅打偏的概率，加快部分射门动作。出球速度主要看脚下力量与力量条。 |
| [头球 · Heading](heading.md) | 头球影响头球方向误差、部分动作的球速和选择。争顶后的出球偏差还看双方身体条件。 |
| [定位球 · Set Piece Taking](set-piece-taking.md) | 定位球影响直接任意球、长任意球等重开球的误差与旋转，还参与近门柱任意球的二次判定。运动战不读这项。 |
| [弧度 · Curl](curl.md) | 弧度增加弧线射门、弧线传球和高球传中的侧旋。普通直线地传和直线劲射不受这项影响。 |
| [防守意识 · Defensive Awareness](defensive-awareness.md) | 防守意识影响 AI 盯人调整频率、封堵范围、传球后的反应和部分防守加速。手控球员也受封堵范围影响。 |
| [抢断 · Tackling](tackling.md) | 抢断影响伸脚角度、站抢与铲球范围、铲球速度和接触误差，也决定断下对方来球时的第一脚推球。 |
| [积极性 · Aggression](aggression.md) | 积极性决定远距离抢断能从多远发动，也影响 AI 逼抢和切换盯人方式。犯规、出牌及抢断成功判定均不直接读取它。 |
| [防守参与度 · Defensive Engagement](defensive-engagement.md) | 防守参与度决定 AI 何时跟防、切传球路线、回冲归位和加入夹抢。不同任务各有计时。 |
| [守门员意识 · GK Awareness](gk-awareness.md) | 守门员意识影响基础反应延迟、提前移动、站位误差、出击决策及无球加速。 |
| [守门员接球 · GK Catching](gk-catching.md) | 守门员接球提高可抱住的球速上限，并影响抱球动作的等待和伸展。扑出球另读解围。 |
| [守门员解围 · GK Parrying](gk-parrying.md) | 守门员解围决定扑出动作的伸展与计时，也改变扑出时的球速和方向参数。抱球另算。 |
| [守门员反应 · GK Reflexes](gk-reflexes.md) | 守门员反应影响近射最快响应、二次瞄准时间窗和反应扑救评分。远射逐渐改读覆盖。 |
| [守门员覆盖 · GK Reach](gk-reach.md) | 守门员覆盖影响侧扑伸展、远射最低反应时间和部分近身动作。6.2 单独削弱了封堵动作中的覆盖加成。 |
| [速度 · Speed](speed.md) | 速度决定冲刺上限。带球极速同时取决于盘球。步行和普通跑速不随速度属性变化。 |
| [加速 · Acceleration](acceleration.md) | 加速决定起跑到极速所需时间，也略微影响急停和转身动画。部分 AI 跑动会先和意识属性取平均。 |
| [脚下力量 · Kicking Power](kicking-power.md) | 脚下力量主要提高射门球速，距离越近差距越小。方向和高度误差另算，球速受动作限制。 |
| [跳跃 · Jumping](jumping.md) | 跳跃和身高共同决定头球触及高度。门将另有两个扑出动作，高球手部伸展也受影响。 |
| [身体接触 · Physical Contact](physical-contact.md) | 身体接触主要比较双方差值，影响碰撞位移、肩部对抗、受压出球和争顶误差。速度差与碰撞方向也参与判定。 |
| [身体平衡 · Balance](balance.md) | 身体平衡影响踉跄后恢复、肩撞规避与滑铲躲避。是否倒地取决于碰撞和抢断条件。普通转向与射门不直接读取平衡。 |
| [体力 · Stamina](stamina.md) | 体力决定总容量，移动速度决定消耗。持球冲刺另有短期储备，两者影响不同的属性和动作。 |
