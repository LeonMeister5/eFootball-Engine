# 速度 / Speed

- 稳定属性 ID：speed
- 目标版本：v6.2.0（2026-12-15）
- 研究状态：第一轮证据筛查；未完成当前版本验证

## 独立结论

| 结论 ID | 类型 | 内容 | 出处 | 状态 |
|---|---|---|---|---|
| speed-001 | 作用 | 无球移动极速；官方5.2调整低数值与高数值的差距。 | [K5](../evidence/first-pass-2026-12-15.md#k5) | 官方历史 |
| speed-002 | 交互 | 与带球速度及体力相关，但具体函数待复核。 | [E](../evidence/first-pass-2026-12-15.md#e)、[S](../evidence/first-pass-2026-12-15.md#s) | 研究摘要 |

## 阈值与收益模型

100米示例同时改变速度与加速，不能识别单属性断点。

本轮未录入可直接供优化器使用的数值函数。来源发表日期不等同于实际测试版本；除官方注明版本外均待确认。候选断点不是正式推荐目标。


## 2026-12-17 深度调查（partial）

目标 v6.2.1；官方发布已确认。以下为历史候选，不进入正式优化器。

| ID | 机制与条件 | 分类 / 状态 | 证据 |
|---|---|---|---|
| speed-003 | 无球冲刺计划极速，40–59、60–89、90–120 的每点收益分别约 0.027、0.145、0.061 km/h；有效输入跨越 >=60、>=90 时斜率变化，精确离散端点待核 | benefit_breakpoint 候选；非动作解锁 | S20-A |
| speed-004 | 理论极速在有效值 99 为32.5、120 为33.8 km/h；动画实际能否超过32.5未知 | benefit_cap 未证实；120仅观察端点 | S20-A |
| speed-005 | 带球计划极速候选为 26.5+6√(s*d)-c km/h，s,d 为内部评分而非面板值，c=1.8 或特定带球类型0.75；评分完整映射及动作条件未知 | 冲突待核 | S20-A/B |
| speed-006 | 剩余体力低于70%时速度有效值下降，10%时报告倍率0.90；增能额外值不受此项衰减；完整插值与叠加顺序未知 | 历史候选 | S20-A |
| speed-007 | 普通走跑速度与冲刺上限分离；报告称身高体重不进入极速函数、速度不直接增加体力消耗 | 历史候选；不排除动画或其他机制间接影响 | S20-A |

S20-A：eFootball Explained，[Speed](https://efootballexplained.com/stats/speed/)，定位 What a point buys / How it works / In numbers / The maths；Android 11.1.1，2026-10；作者自述代码审计，独立复现、样本量及精确函数锚点未知；访问2026-12-17。
S20-B：Forensic Lab，[Speed](https://efootball-lab.com/en/stats/20)，检索摘要显示65:35加权模型；实际打开仅返回页面框架，不能核实公式、输入单位或版本，暂作冲突线索，不作独立验证。
S20-C：[Threshold Field Guide](https://semin1c.github.io/efootball-threshold-guide/)，检索线索指向珠海2026-08-27/28速度实验及96与99修正；原文尚未取得，不能作为已验证实验。
S20-D：KONAMI，[v6.2.1发布公告](https://www.konami.com/efootball/en/topic/news/6246)，2026-12-17，全平台；未明确披露速度数值函数，不能证明历史函数不变。

待恢复：取得珠海原始实验、核对96–99实际收益与动画上限、复核带球冲突及当前版本；无已证实硬阈值或全局收益上限。

## 2026-12-18 深度调查补充（researched）

| ID | 机制与条件 | 分类 / 状态 | 证据 |
|---|---|---|---|
| speed-008 | 固定加速80、静止起跑40米，速度40/80/90/99的计划耗时分别5.80/5.40/5.28/5.24秒；90至99差0.04秒；不是实测 | 历史候选，非阈值 | S20-A，In numbers / Sprint 40 m |
| speed-009 | v6.0.0无球实验二手整理称96至99仍有收益但斜率较低；10月逆向转载未发现该断点 | benefit_breakpoint 冲突；精确边界、原因未知 | S20-E/F |
| speed-010 | 8月28日转载描述修改双增能至111，106–110仍线性，99与111对跑；支持超过99仍有收益，但不能证明动画完整实现理论极速 | 历史候选；全局上限未知 | S20-G |

S20-E：[Threshold Field Guide](https://semin1c.github.io/efootball-threshold-guide/)，Speed / Source notebook 04–05，2026-09-27复核；二手整理，v6.0.0，移动端复现未知。
S20-F：[eFootball School 逆向转载](https://efootball.cz/en/school/9129060a-f7dd-4bba-a52c-3f76cdd2c247-skryta-cisla-skillu-co-odhalila-dekompilace-efootballu)，10. Speed；转述Amadeusz 2026-10-17研究；原始扫描未核，版本精确映射未知。
S20-G：[Amadeusz 111 Speed 英文转载](https://www.reddit.com/r/Amadeusz/comments/1w0ua91/hits_111_speed_the_first_player_to_reach_this_in/)，2026-08-28，正文106–110及99对111段；原始中文、图像视频、样本量、平台及精确测试版本未独立核实。
以上访问2026-12-18。官方S20-D再次核实v6.2.1发布，未公布速度函数。无当前版独立复测；带球65:35与几何平均冲突仍未解决，输入映射及动作条件未知。硬阈值与全局收益上限均未知，不将候选写入正式评分。本轮调查结束，保留上述具体缺口。
