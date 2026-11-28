# -*- coding: utf-8 -*-
"""重排器：对检索 Top-K 结果做属性一致性重排。

技巧：检索初排后，用「属性一致性」做二次排序——与查询 SKU 的已知属性
（品牌/品类/规格/包装）越一致的候选越靠前。这能把「包装近似但属性差一个」
的错误候选压下去，显著提升精确匹配率。
"""
class Reranker:
    def __init__(self):
        pass

    def rerank(self, candidates, sku_map, query_attrs):
        """candidates: [(sku_id, score)]；sku_map: {sku_id: SKU}；query_attrs: dict。
        返回按 (属性一致数, 原分数) 降序的新列表。
        """
        def consistency(sku_id):
            s = sku_map[sku_id]
            a = s.attributes
            score = 0
            for k in ("品类", "品牌", "规格", "包装"):
                if query_attrs.get(k) == a.get(k):
                    score += 1
            return score

        return sorted(candidates, key=lambda x: (consistency(x[0]), x[1]), reverse=True)
