# 守门员接球 / GK Catching

- 稳定属性 ID：gk-catching
- 目标版本：v6.2.0（2026-12-15）
- 研究状态：第一轮证据筛查；未完成当前版本验证

## 独立结论

| 结论 ID | 类型 | 内容 | 出处 | 状态 |
|---|---|---|---|---|
| gk-catching-001 | 作用 | 接球动作可用时间及来球速度判定。 | [G](../evidence/first-pass-2026-12-15.md#g) | 逆向报告待复核 |
| gk-catching-002 | 断点 | 普通接球时间检查59、90；另一计数检查52、67、81、96；一项来球速度上限99。 | [G](../evidence/first-pass-2026-12-15.md#g) | 候选断点 |

## 阈值与收益模型

各断点对应不同检查，不是统一接球阈值。

本轮未录入可直接供优化器使用的数值函数。来源发表日期不等同于实际测试版本；除官方注明版本外均待确认。候选断点不是正式推荐目标。


## 深度调查 2026-12-17

来源 A：eFootball Explained, [GK Catching](https://efootballexplained.com/stats/gkc/)，定位 How it works / The maths；作者未署名，Android 11.1.1（2026-10），自报代码审查，样本量 null。来源 B：wyzzzzzzz，[A Study of the Five Goalkeeping Stats](https://efhub.com/articles/261116_1-a-study-of-the-five-goalkeeping-stats)，原发 2026-10-31、转载 11-16，§2.1、2.4、Threshold Summary；离线分析，版本/平台/样本量 null。两者独立性未知。访问均为 2026-12-17。

| ID | 机制 | 边界及效果 | 来源 | 状态 |
|---|---|---|---|---|
| gk-catching-003 | 接球速度资格 | 40→99：92→110 km/h，近似线性；>=99 局部上限，增能不提高此上限 | A How it works | 历史候选 |
| gk-catching-004 | 接球动作时间 | <=58：2更新周期；59–89：1；>=90：0；离散计时边界，非全局动作解锁 | A The maths；B §2.1 | 历史候选 |
| gk-catching-005 | 突发来球计数 | >=52/67/81/96 各降低要求；具体计数未知 | B Threshold Summary | 候选 |
| gk-catching-006 | 动作伸展 | 双手接球91/100参考边界；100/101局部取整相同；具体函数未知 | B §2.1、Additional Notes | 候选 |
| gk-catching-007 | 评分转换 | >100 时候选转换 100+(x-100)/2；<90 评分乘0.98；慢球<50 km/h接球另取接球、反应、覆盖最大值，跳过上述修正 | A The maths | 历史候选 |
| gk-catching-008 | 射门后接球最早时机 | 40约0.37秒，99约0.22秒；中间函数未知 | A The maths | 历史候选 |

003 的近似插值（非原始函数）：v≈92+18×(min(x,99)-40)/59，限40–120报告范围；x为接球输入，精确取整未知。004 的周期约37ms，不能直接加到008。低球接球动作选择另有速度限制（64–90 km/h），与距离和高度有关，完整条件未知。接球与扑挡评分应分开；快速低接球的动作调整可能读取反应（B §2.4），不可将所有接球动作归为单一属性。

官方：[v6.0.0](https://www.konami.com/efootball/en/page/v6/versioninfo_v6-00) Goalkeeper 确认新增接球动画并修改头球回传接球判定；[v6.2.0](https://www.konami.com/efootball/en/topic/news/6189) 2026-12-03 调整近距离扑救与预判；[v6.2.1预告](https://www.konami.com/efootball/en/topic/news/6234) 12-15公告计划12-17发布，实际部署未确认。官方均未给接球属性数值边界。

缺口：公式图未读取、计数具体值、增能与状态输入顺序、独立当前版本实测、珠海本人接球单变量实验未取得。候选不得进入正式优化器。保留第一轮记录；本轮已完成原文调查，不代表机制已证实。
