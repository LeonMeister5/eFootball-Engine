# 定位球 · Set Piece Taking

定位球影响直接任意球、长任意球等重开球的误差与旋转，还参与近门柱任意球的二次判定。运动战不读这项。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/sp/) · [版本对照](../docs/VERSION-PATTERN.md)

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 预计入网位置距门柱，米以内 **1** | 场景条件 | 直接任意球原本会进时，可能从原瞄准方向重新抽取误差，重抽后仍可能得分。 | [The maths](https://efootballexplained.com/stats/sp/) |
| 定位球 **60、80、90、99** | 样本 | 上述重抽率约为 57%、11%、2.5%、1%。80 和 90 是观测点，未据此认定斜率突变。 | [The maths](https://efootballexplained.com/stats/sp/) · [In numbers](https://efootballexplained.com/stats/sp/) |
| 定位球 **40、90、99、120** | 样本 | 击球误差倍率约为 0.63、0.44、0.41、0.34。逆自然旋转方向时扣 5 点输入。 | [The maths](https://efootballexplained.com/stats/sp/) · [In numbers](https://efootballexplained.com/stats/sp/) |
| AI 点球瞄准 | 计算 | 0.6 × 定位球 + 0.4 × 射门。移动端实际击球未启用该误差，AI 规划仍使用。 | [The maths](https://efootballexplained.com/stats/sp/) |
| 定位球侧旋 | 计算 | 逆向页给出 0.6 × 弧度 + 0.4 × 定位球。 | [The maths](https://efootballexplained.com/stats/sp/) |

**待查**　角球和球门球对应哪些重开球类别？重抽概率的完整函数未公开。

[属性索引](README.md)
