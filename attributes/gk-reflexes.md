# 守门员反应 · GK Reflexes

守门员反应影响近射最快响应、二次瞄准时间窗和反应扑救评分。远射逐渐改读覆盖。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/gkr/) · [版本对照](../docs/VERSION-PATTERN.md)

**6.2 改动**　近射预判和响应已调整。下表为调整前的计时。

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 反应达到 **80** | 离散变化 | 重瞄窗口增加约 37 ms，11 米内全额，16 米起无此增量。 | [Step](https://efootballexplained.com/stats/gkr/) |
| 反应 ≥ **85** | 解锁判定 | 一个按比赛时钟取样的检查必过，低于此值时通过比例为反应 ÷ 85。 | [The maths](https://efootballexplained.com/stats/gkr/) |
| 反应达到 **90** | 离散变化 | 反应扑救不再额外等待。三类动作的评分在 90 及以下为（反应 − 40）÷ 2 + 65，之后直接取反应。 | [The maths](https://efootballexplained.com/stats/gkr/) · [Goalkeeping stats](https://efhub.com/articles/261116_1-a-study-of-the-five-goalkeeping-stats) |
| 反应达到 **91** | 离散变化 | 反应窗口达到 9 周期，约 0.33 秒。珠海另记录 69、91 两处选型变化。 | [In numbers](https://efootballexplained.com/stats/gkr/) · [Goalkeeping stats](https://efhub.com/articles/261116_1-a-study-of-the-five-goalkeeping-stats) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 来球距离，米 **8、20** | 场景条件 | 8 米内取反应，8–20 米混合反应与覆盖，20 米起取覆盖。 | [What it does](https://efootballexplained.com/stats/gkr/) |
| 旧版 8 米内，反应 **40、99、120** | 样本 | 最快响应约 100、63、50 ms。 | [How it works](https://efootballexplained.com/stats/gkr/) |

**待查**　6.2 近射更新后的最短响应曲线待复测。珠海 69 档的选型条件未从图中读出。

[属性索引](README.md)
