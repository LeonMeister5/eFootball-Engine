# 证据规范

研究来源不限于珠海 Amadeusz、逆向工程或官方公告。来源不是产品本身，最终产物是独立的机制结论和可计算模型。

每条结论至少关联一个可定位出处；视频记录时间戳，文章记录章节，逆向研究记录版本和相关函数/数据的公开出处，不复制专有代码。证据不足时标记待验证。

证据记录字段：evidence_id、source_type、author、title、url、locator、published_date、tested_date、game_version、platform、conditions、sample_size、observations、limitations、claim_ids、access_date。未知字段使用 null。

结论记录字段：claim_id、attribute_id、statement、effect_type、conditions、value_range、units、evidence_ids、game_version、status、confidence、contradictions。阈值需明确比较边界、触发条件和证据；测试仅覆盖某区间不等于存在阈值。

状态：待研究、证据不足、当前版本已验证、历史有效但未复核、可能失效、被推翻、版本不明、存在冲突。可信度依据研究质量与适用性，不由作者知名度或日期单独决定。

优先原始来源及近期版本；保留可复核链接与必要摘要，不整篇转载。

## 阈值记录扩展

参见 [阈值分类](../docs/THRESHOLD-TAXONOMY.md)。新增字段 threshold_type、comparison、boundary_value、input_type、effect_below、effect_at_or_above、mechanism_id。记录准确边界及条件，未知为 null；候选分类不等于确认。历史聊天不是第三方原始证据。

## 定量证据优先级 / Quantitative evidence policy

- 优先可核查的逆向工程（reverse engineering）：公式、参数、判定条件及执行顺序；记录版本、原文定位与局限，不因作者声望直接认定正确。
- 珠海 Amadeusz 的当前及历史量化研究、其他可复现的控制变量实验用于补充或检验机制；同源转述不算独立验证。历史结果可保留为候选参数，不自动视为当前版已验证。
- 有明确样本、方法的调查及统计分析用于评价层，不直接推导底层公式。知名创作者无数据的观点仅作研究线索。
- 科乐美官方公告仅用于版本号、日期等元数据，不以其定性描述推导定量机制或作为数值验证。
- 无数据支持的普通玩家评论不纳入机制或客观评级证据。项目所有者的个人经验和意见同样不是客观证据：记录为研究假设、待验证问题或个人偏好配置；认真考虑并独立检验，不因所有者身份提高证据权重。偏好可影响个性化推荐，但不得改变客观机制。
- 审核必须打开原始来源，区分全文、摘要、未读公式图和访问失败；不能把链接存在当作已验证。无法复核的结论保留不确定性，不编造数值或出处。
