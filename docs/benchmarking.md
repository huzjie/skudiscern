# 评测基准

## 三类任务

1. **属性判别**：`AttributeClassifier` 判口味/规格，指标=准确率。
2. **精确 SKU 匹配**：`SkuMatcher` 命中唯一 sku_id，指标=Recall@K / MRR。
3. **编码器对比**：coarse vs fine vs mock(skill) 的准确率曲线。

## 核心断言

- `fine` 的属性判别准确率显著高于 `coarse`。
- 准确率随 `skill` 单调不减，`skill=1.0` 达上界、低 skill 退化到随机。

这些断言全部确定性、可进 CI。
