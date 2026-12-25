# 防守意识 · Defensive Awareness

防守意识影响 AI 盯人调整频率、封堵范围、传球后的反应和部分防守加速。手控球员也受封堵范围影响。

[eFootball Explained · Android 11.1.1](https://efootballexplained.com/stats/da/) · [版本对照](../docs/VERSION-PATTERN.md)

## 关键数值

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| AI 盯人输入达到 **61、71、81、91、96、101、106** | 离散变化 | 基础更新间隔从 12 周期依次降至 10、8、6、4、3、2、1。实战按球和盯人对象位置可延长至两倍。 | [How it works](https://efootballexplained.com/stats/da/) · [In numbers](https://efootballexplained.com/stats/da/) |
| 防守意识 ≥ **65** | 离散变化 | 对方起脚后，一项封堵时机检查从第 4 周期提前到第 3 周期。 | [The maths](https://efootballexplained.com/stats/da/) |
| 防守意识 ≥ **96** | 收益上限 | 出球后宽松重搜动作的窗口归零。40 时保留 8 周期。 | [The maths](https://efootballexplained.com/stats/da/) |
| 防守意识 ≥ **99** | 收益上限 | 对手传球后的额外延迟消失。50 以下最多多等 0.1 秒。 | [The maths](https://efootballexplained.com/stats/da/) |

## 场景与计算

| 条件 | 类型 | 效果 | 原文章节 |
|---|---|---|---|
| 防守意识 **40、60、80、99、120** | 样本 | 封堵动作向球调整的最大幅度约为基准的 1、2、3、4、5 倍。封堵技能局部 +5，可超 99。 | [In numbers](https://efootballexplained.com/stats/da/) · [The maths](https://efootballexplained.com/stats/da/) |
| 盯人技能 | 交互 | 盯人表在比赛值上加 5，加成限至 99。101、106 档需靠属性本身达到。 | [The maths](https://efootballexplained.com/stats/da/) |
| 系统选中对位或执行盯人 | 计算 | 有效加速取（加速 + 防守意识）÷ 2。其他回防跑动不能一概套用。 | [The maths](https://efootballexplained.com/stats/da/) · [Match-up and man marking](https://efhub.com/articles/261207_8-the-mechanic-that-overhauls-defender-builds) |

**待查**　系统如何选中对位防守人？二次封堵搜索窗口缩短的净效果待测。

[属性索引](README.md)
