# -*- coding: utf-8 -*-
"""SKU 检索：给定查询（视觉/文本/联合嵌入），返回最匹配的 SKU。"""
from .index import SkuIndex


class SkuSearch:
    def __init__(self, index=None):
        self.index = index or SkuIndex()

    def search(self, query_emb, k=5):
        return self.index.nearest(query_emb, k=k)
