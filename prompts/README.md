# 提示词模板

本目录提供 6 套可直接喂给任意多模态大模型的提示词模板，对应细粒度 SKU 判别的
关键环节。每个模板都是「任务 + 约束 + 输出格式」三段式，可直接复用。

| 文件 | 用途 |
|---|---|
| `attribute_discriminate.md` | 属性级判别（判口味/规格） |
| `sku_match.md` | 精确 SKU 匹配（检索） |
| `hard_negative_generate.md` | 困难负样本生成 |
| `fine_grained_reason.md` | 细粒度差异定位与解释 |
| `catalog_extract.md` | 从商品图提取结构化属性 |
| `eval_judge.md` | 判别结果自动判定 |
