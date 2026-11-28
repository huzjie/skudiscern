# -*- coding: utf-8 -*-
"""SKU 匹配器：给定查询表征，在目录里做最近邻，返回精确 SKU。

这是「精确 SKU 匹配」——比属性级判别更进一步：直接从候选 SKU 库里命中唯一
sku_id。用于「拍一张货架图，找到具体是哪个 SKU」的检索场景。
"""
from ..utils.vector import cosine


class SkuMatcher:
    def __init__(self):
        pass

    def match(self, query_emb, catalog_embs):
        """catalog_embs: list[(sku_id, emb)]，返回按相似度降序的 [(sku_id, score)]。"""
        scored = [(sid, cosine(query_emb, emb)) for sid, emb in catalog_embs]
        scored.sort(key=lambda x: -x[1])
        return scored
