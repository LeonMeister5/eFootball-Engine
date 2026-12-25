# 进攻意识 · Offensive Awareness

进攻意识影响 AI 队友何时有资格跑位、攻守转换时目标位置的移动，以及部分无球跑动的加速。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/oa/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 反击候选等待 **86** | 收益拐点 | 珠海记录此处收益改变，93 起等待不再缩短。 | [§1–4 · runs and transitions](https://efhub.com/articles/261116_2-offensive-awareness-mechanics-explained) |
| 支援跑位 ≥ **93** | 收益上限 | 较短的支援跑位等待从 40 时的 9 个周期降到零。 | [How it works](https://efootballexplained.com/stats/oa/) |
| 主要进攻跑位 ≥ **97** | 收益上限 | 持球人发起特定动作后，附近三名 AI 候选中的队友可免等待参加选择。是否入选另行判定。 | [How it works](https://efootballexplained.com/stats/oa/) |
| 进攻意识 **40、60、80、90、97** | 离散变化 | 主要跑位等待为 27、17、8、4、0 个周期，每周期约 37 ms。 | [In numbers](https://efootballexplained.com/stats/oa/) · [How it works](https://efootballexplained.com/stats/oa/) |
| 进攻意识 ≥ **99** | 收益上限 | 本方重开球提前移动量最多约 0.52 秒。同队传球后的额外反应延迟也在 99 消失。 | [The maths](https://efootballexplained.com/stats/oa/) |
| 加速与进攻意识的联合评分 **60、90** | 收益拐点 | 部分无球跑动用两者平均值，计入增能。分段发生在联合输入上。 | [The maths](https://efootballexplained.com/stats/oa/) · [§1–4 · runs and transitions](https://efhub.com/articles/261116_2-offensive-awareness-mechanics-explained) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 进攻意识 > **85** | 场景条件 | 夺回球权后加快阵型目标切换。99 缩短约 0.12 秒，120 缩短约 0.30 秒。实际到位还取决于速度与路线。 | [The maths](https://efootballexplained.com/stats/oa/) · [§1–4 · runs and transitions](https://efhub.com/articles/261116_2-offensive-awareness-mechanics-explained) |

**待查**　珠海的反击候选与逆向页的支援跑位是否同一分支？补射等待图未读出。

[属性索引](README.md)
