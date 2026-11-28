# -*- coding: utf-8 -*-
"""SKU 向量索引：目录级嵌入缓存 + 线性扫描最近邻。

规模不大时线性扫描已足够精确，且零依赖、可复现；索引只缓存嵌入向量，
避免每次查询都重新编码整个目录。
"""
from ..utils.vector import cosine


class SkuIndex:
    def __init__(self):
        self._items = []  # list[(sku_id, emb)]

    def build(self, skus, encoder):
        self._items = [(s.sku_id, encoder.embed(s.signature)) for s in skus]

    def add(self, sku_id, emb):
        self._items.append((sku_id, emb))

    def __len__(self):
        return len(self._items)

    def nearest(self, query_emb, k=5):
        scored = [(sid, cosine(query_emb, emb)) for sid, emb in self._items]
        scored.sort(key=lambda x: -x[1])
        return scored[:k]
