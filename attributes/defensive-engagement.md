# 防守参与度 / Defensive Engagement

- 稳定属性 ID：defensive-engagement
- 目标版本：v6.2.0（2026-12-15）
- 研究状态：第一轮证据筛查；未完成当前版本验证

## 独立结论

| 结论 ID | 类型 | 内容 | 出处 | 状态 |
|---|---|---|---|---|
| defensive-engagement-001 | 作用 | AI封堵传球路线时的位置修正频率受该属性与拦截技能共同影响。 | [K6](../evidence/first-pass-2026-12-15.md#k6) | 官方6.0 |
| defensive-engagement-002 | 作用 | 二手机制说明还涉及回防与跟随对手。 | [E](../evidence/first-pass-2026-12-15.md#e) | 二手待复核 |

## 阈值与收益模型

具体修正频率阈值未知。

本轮未录入可直接供优化器使用的数值函数。来源发表日期不等同于实际测试版本；除官方注明版本外均待确认。候选断点不是正式推荐目标。


## 2026-12-17 深度研究（partial）

目标 v6.2.0；官方 [2026-12-03 移动版公告](https://www.konami.com/efootball/zh-tw/topic/news/6189) 确认版本发布，不证明旧参数延续。以下逆向为作者自报 Android 11.1.1（2026-10），非本项目独立扫描；样本量、测试日、函数地址未知。访问日 2026-12-17。

| 结论 ID | 机制及输入 | 边界/数值/条件 | 证据 | 状态 |
|---|---|---|---|---|
| defensive-engagement-003 | AI跟随战术指定对手的启动等待；含增能 | 40/60/85/99/120 对应 1.85/0.89/0.41/0.22/0.04 秒；约27Hz离散更新；平方根型描述，完整函数未知；85非硬阈值，120仅测试端点 | DE-E1 | 历史候选 |
| defensive-engagement-004 | 传球后AI切断线路等待 | 输入<=50 为0.74秒，85为0.22秒，99为0；50收益起点、99局部上限候选；双人夹抢或未识别团队指令可跳过等待；拦截技能局部+5 | DE-E1, DE-K1 | 历史候选 |
| defensive-engagement-005 | 回到阵型位置的冲刺触发距离 | 距离>19-0.1×DE 米（含增能）；对手6米内另有修正：<=55 加至多5米，>=65 无额外距离；中间函数未知；Track Back 局部+5 | DE-E1 | 历史候选 |
| defensive-engagement-006 | 丢球后切换防守模式 | 局部收益上限随条件改变：体力充足65，低攻防等级50，体力<=20%时可至80；完整联合函数未知 | DE-E1 | 历史候选 |
| defensive-engagement-007 | 封堵传球路线的重新规划 | 40/99/120 对应13/4/1更新周期；含增能；拦截局部+5且技能修正不超过99；120为观察端点，不外推 | DE-E1, DE-K1 | 历史候选 |
| defensive-engagement-008 | AI上抢范围与回追技能 | DE80无技能2.77米、有技能4.42米；DE120无技能3.50米；作者报告局部DE+5及额外1.5米；适用AI压迫，非伸脚距离；完整函数、增能及位置条件未知 | DE-A1 | 版本不明候选 |
| defensive-engagement-009 | 传球后非接球队员的反应等待 | 40至99最多缩短80%，基准0.4–0.8秒随位置变化；包括被选中的手控球员；不等于手控输入延迟 | DE-E1 | 历史候选 |

### 来源定位
- DE-E1: eFootball Explained, [Defensive Engagement](https://efootballexplained.com/stats/de/)，More detail / In numbers / The maths；作者自报 Android 11.1.1，2026-10，发表日未知。
- DE-K1: KONAMI, [v6.0.0 Version Info](https://www.konami.com/efootball/en-us/page/v6/versioninfo_v6-00)，Defense：明确防守参与度和 Interception 影响封堵路线的位置修正频率；未公开数值。官方历史证实作用，不证实上述参数。
- DE-A1: Amadeusz, [Give Everyone Track Back and Wreak Havoc!](https://efhub.com/articles/261120_3-give-everyone-track-back-and-wreak-havoc)，2026-11-20，How Track Back works；实际测试版本、样本量未知。
- DE-F1: [Forensic Lab](https://efootball-lab.com/en/stats/14)，Hard Engine Mechanics / Mathematical formula；版本及独立复现未知。其88硬阈值缺少可复核测试，且给出的连续公式不能证明88处动作跳变，暂不采纳78/88/92目标。

### 缺口与后续
补查 Interception、Track Back 的位置/风格限制及局部截断、第二压迫者计时、Pass Disruptor 的冲刺等待。当前版独立复测、完整函数、动作ID、来源独立性均未知。所有候选暂不进入正式优化器。保留第一轮记录。

## 2026-12-17 补充调查（researched）

版本核查：KONAMI [12月15日公告](https://www.konami.com/efootball/en/topic/news/6234) 预告12月17日全平台 v6.2.1；访问时尚无部署完成证据。以下为同一逆向作者的 Android 11.1.1（2026-10）报告，不是独立复现；访问日2026-12-17，具体测试日、样本量及函数地址 null。

| ID | 机制、条件与候选边界 | 来源 | 状态 |
|---|---|---|---|
| defensive-engagement-010 | Interception：线路任务等待在有效DE>=94（有技能）或>=99（无技能）归零，局部收益上限；80时0.22/0.30秒。位置重算技能修正至多一个更新周期，技能加值不跨99；双人夹抢跳过等待。 | DE-E2 | 历史候选 |
| defensive-engagement-011 | Interception：对盯防对象的传球反应等待乘0.6，独立于DE，99仍有用；线路任务主要由AI执行，手控需辅助设置。 | DE-E2 | 历史候选 |
| defensive-engagement-012 | Track Back：无位置限制；局部DE+5不跨99，基础回位冲刺距离减少0.5米，附近对手条件下51–64可减少至3米；丢球后5秒内另有盯人距离修正（5至15米），不是同一上抢机制，不能与DE-A1的1.5米直接相加。 | DE-E3 | 历史候选 |
| defensive-engagement-013 | 第二压迫者（AI）：普通/破坏者基础等待16/14周期，最多减少5/6周期；40–60、60–99、99–120分别贡献10%、80%、10%的减量；60及99为收益拐点候选，取整方式未明确；120为观察端点。破坏者额外选择范围5米，适用CB/LB/RB/DMF/CMF/LMF/RMF，后两位置与游戏文字有差异。 | DE-E4 | 历史候选 |
| defensive-engagement-014 | 线路冲刺等待：DE50至99普通1.0至0.26秒，Pass Disruptor 0.59至0.11秒；夹抢局部+30并忽略拦截技能修正；完整函数未知。 | DE-E1, DE-E2 | 历史候选 |

来源（均为 eFootball Explained，发表日未知）：
- DE-E2 [Interception](https://efootballexplained.com/skills/interception/)，Which stats it reads / The maths。
- DE-E3 [Track Back](https://efootballexplained.com/skills/track-back/)，When it applies / Which stats it reads / Common questions。
- DE-E4 [The Destroyer](https://efootballexplained.com/playing-styles/the-destroyer/)，The maths / In numbers。

本轮深度调查结束：未确认当前版硬阈值；保留历史候选及官方历史作用证据。当前版独立复测、完整函数、取整规则、团队指令ID、技能叠加及珠海实验实际版本仍缺；不进入正式优化器。原 partial 段保留为历史快照。
