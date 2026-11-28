# -*- coding: utf-8 -*-
"""困难负样本挖掘：找出「包装近似」的 SKU 对。

定义：两个 SKU 若属于同一品类、同一品牌、同一规格、同一包装，仅「口味」不同，
它们就是一对「困难负样本」——通用 VLM 几乎无法区分，却是细粒度判别的试金石。
"""
from ..utils.vector import cosine


class HardNegativeMiner:
    def __init__(self, encoder=None):
        self.encoder = encoder

    def is_hard_pair(self, a, b):
        """a、b 仅口味不同、其余属性一致 -> 困难负样本对。"""
        if a.category != b.category:
            return False
        if a.brand != b.brand:
            return False
        if a.spec != b.spec:
            return False
        if a.pack != b.pack:
            return False
        return a.flavor != b.flavor

    def mine(self, skus, max_pairs=None):
        """暴力枚举所有困难负样本对，返回 list[(sku_a, sku_b)]。"""
        pairs = []
        n = len(skus)
        for i in range(n):
            for j in range(i + 1, n):
                if self.is_hard_pair(skus[i], skus[j]):
                    pairs.append((skus[i], skus[j]))
        return pairs if max_pairs is None else pairs[:max_pairs]

    def top_similar_hard_pairs(self, skus, k=10):
        """用编码器找「嵌入最接近」的困难负样本对（最难的）。"""
        pairs = self.mine(skus)
        if not self.encoder:
            return pairs[:k]
        scored = []
        for a, b in pairs:
            ea = self.encoder.embed(a.signature)
            eb = self.encoder.embed(b.signature)
            scored.append((cosine(ea, eb), a, b))
        scored.sort(key=lambda x: -x[0])
        return [(a, b) for _, a, b in scored[:k]]
