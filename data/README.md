# 属性数据

[order.json](order.json) 对应 26 个属性文件名。id 和英文名称供检索，中文与英文共用同一组机制。示例见 [盘球](dribbling.json)。

- source 指向 [sources.json](sources.json)。机制 evidence 包含来源及章节。review 记录目标版本和版本对照，原文的 version 单独保存。
- mechanisms[].id 由属性 ID 和机制名组成。type 使用 [阈值分类](../docs/THRESHOLD-TAXONOMY.md)，另含 discrete、condition、formula、samples、interaction、conflict。
- input 和 values 一起描述条件。只有带 outputs 的序列可按位置一一对应数值与 unit。样本之间不默认线性。tick 约为 37 ms。
- reported 表示原作者报告，conflict 表示冲突。applicability 的 source_build 限定到引用来源，recheck_6.2 提醒重新检查门将分支，6.2_block_update 标识封堵变更。
- [带球极速计算](../tools/formulas.py) 使用内部评分。尚未建立映射的公式和动作条件保留文字，不能直接输入面板值执行。

生成文档用 `python3 tools/render.py`。检查用 `python3 tools/render.py --check` 和 `python3 tools/test_data.py`。
