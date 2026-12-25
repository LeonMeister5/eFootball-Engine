# 跳跃 · Jumping

跳跃和身高共同决定头球触及高度。门将另有两个扑出动作，高球手部伸展也受影响。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/jump/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 门将跳跃 ≥ **85** | 解锁判定 | 此前动作均不合适时可再试两种扑出动作，分别对应胸至头部高度和极高球。85 与 99 在该分支等效。 | [The maths](https://efootballexplained.com/stats/jump/) · [Goalkeeping stats](https://efhub.com/articles/261116_1-a-study-of-the-five-goalkeeping-stats) |
| 跳跃 + 身体接触 ≥ **172** | 解锁判定 | 一项 AI 制空威胁判断成立。射门或头球达到 91 也可满足。 | [The maths](https://efootballexplained.com/stats/jump/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 跑速 km/h **16、22** | 场景条件 | 超过 16 开始减小跳幅，22 起使用半跳。跳跃 40 到 99 的触及增量从约 44 厘米降至 34 厘米。 | [How it works](https://efootballexplained.com/stats/jump/) |
| 185 cm，完整起跳 **40、70、99、120** | 样本 | 触及约 2.17、2.39、2.60、2.76 米。每点约 0.74 厘米，身高每厘米约增 0.67 厘米。 | [What a point buys](https://efootballexplained.com/stats/jump/) · [In numbers](https://efootballexplained.com/stats/jump/) |
| 极高球，门将跳跃 **40、99、120** | 样本 | 约 2.4 米以上且随身高调整，手部额外伸展上限约 26、36、39 厘米。起身二扑、受压抱球时超过 80 最多再增 2 厘米。 | [The maths](https://efootballexplained.com/stats/jump/) |

**待查**　哪些头球动作强制使用小跳？高球伸手界线如何按身高缩放？

[属性索引](README.md)
