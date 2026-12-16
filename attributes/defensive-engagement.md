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
