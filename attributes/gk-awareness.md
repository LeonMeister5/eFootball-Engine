# 守门员意识 / GK Awareness

- 稳定属性 ID：gk-awareness
- 目标版本：v6.2.0（2026-12-15）
- 研究状态：第一轮证据筛查；未完成当前版本验证

## 独立结论

| 结论 ID | 类型 | 内容 | 出处 | 状态 |
|---|---|---|---|---|
| gk-awareness-001 | 作用 | 扑救前定位误差的一个随机分量随属性提高而缩小。 | [G](../evidence/first-pass-2026-12-15.md#g) | 逆向报告待复核 |
| gk-awareness-002 | 断点 | 99使该误差分量为零；与加速取平均并四舍五入后，移动转换在60、90分段。 | [G](../evidence/first-pass-2026-12-15.md#g) | 候选断点 |

## 阈值与收益模型

99不是所有定位误差消失。

本轮未录入可直接供优化器使用的数值函数。来源发表日期不等同于实际测试版本；除官方注明版本外均待确认。候选断点不是正式推荐目标。

## 2026-12-17 深度调查

本轮状态：researched（调查完成，非机制认证）。目标 v6.2.0；v6.2.1 官方12月15日预告12月17日发布，部署未确认：[公告](https://www.konami.com/efootball/en/topic/news/6234)。

| ID | 机制及边界 | 证据 | 状态 |
|---|---|---|---|
| gk-awareness-003 | 近距离侧扑新增等待：玩家所属球队及 PvP，意识 <=90 约40ms，>=91 为零；接球不适用。离散计时边界，增能读取未知。CPU对手另按难度计算。 | GA-B §3 | 11.2.0候选 |
| gk-awareness-004 | 基础反应延迟：40/90/99/120分别约270/225/200/167ms；90附近边际收益增加，99后下降但仍有收益。含增能；精确函数未知。 | GA-A What a point buys | 历史候选 |
| gk-awareness-005 | 提前启动档位 >=49/58/67/75/84/93，每档约37ms，93局部封顶约222ms；增能条件未知；不等于新版所有扑救可提前启动。 | GA-A The maths | 历史候选 |
| gk-awareness-006 | 无球移动使用意识与加速平均值，GA-C报告半点向上取整，联合90为候选拐点，斜率未知。 | GA-A The maths；GA-C §1.3 | 历史候选 |
| gk-awareness-007 | 传球反应附加等待：<=50最多100ms，>=99归零；输入修正及中间函数未知。 | GA-A The maths | 历史候选 |
| gk-awareness-008 | 可出击球预计3.3秒内到达时，决策等待从最后触球计时；40/80/99/120约480/300/220/110ms，含增能，120仅观察端点。 | GA-A The maths | 历史候选 |
| gk-awareness-009 | 随机横向定位误差上界40约0.5m，99归零；非全部误差。分布、增能及中间函数未知。 | GA-A The maths；GA-C §1.1 | 历史候选 |
| gk-awareness-010 | 官方确认近距离扑救反应、动画速度及单刀预判调整；GA-B报告单刀预判需球距门将>10m，部分封堵动作另受踢球动作已进行约110ms的条件约束。 | GA-K Goalkeeper；GA-B §2–3 | 官方定性确认；数值候选 |

### 证据定位
- GA-A：eFootball Explained，[GK Awareness](https://efootballexplained.com/stats/gka/)，Android 11.1.1，2026-10，作者自报代码审计；访问2026-12-17，原文正文，未取得代码、样本量未知。
- GA-B：eFootball Explained，[What actually changed with the GK close saves](https://efootballexplained.com/articles/gk-close-saves/)，2026-12-03，Android 11.2.0 vs 11.1.1，原文§2–3及Limits；代码比较而非比赛实测，样本量未知，访问2026-12-17。与GA-A同作者，不算独立验证。
- GA-C：eFHUB，[A Study of the Five Goalkeeping Stats](https://efhub.com/articles/261116_1-a-study-of-the-five-goalkeeping-stats)，页面署名 wyzzzzzzz，2026-11-16转载，注明原发10月31日；不能归为Amadeusz本人。实际版本、平台、样本量未知；§1.1、1.3正文已读，公式图未读，访问2026-12-17。
- GA-K：KONAMI，[v6.2.0](https://www.konami.com/efootball/en-us/topic/news/6188)，2026-12-03，主机公告，Gameplay Fixes and Adjustments / Goalkeeper，访问2026-12-17。

### 模型与缺口
91是新版特定等待的离散边界，不是全局上限；93是旧版提前启动局部上限，99是部分误差/等待上限。旧版提前启动与新版封堵限制不得直接相加。GA-B称属性使用方式未变，但新增动作限制改变实际结果。缺少当前补丁独立实测、原始代码、精确取整、增能条件及GA-C公式图；第一轮联合60边界仍未复核。所有数值暂不进入正式优化器。
