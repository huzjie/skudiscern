# -*- coding: utf-8 -*-
"""难度评分：细粒度判别的「难度」= 包装近似的程度。

一条 SKU 的判别难度取决于：与它最近的「近似商品」之间的口味标签区差异。
差异越小（包装越近似），判别越难。评分在 [0,1] 区间，1 表示最难。
"""
from ..utils.vector import l2
from ..catalog.image import PackagingSignature


class DifficultyScorer:
    def __init__(self):
        self._ps = PackagingSignature()

    def flavor_region(self, sig):
        lo, hi = self._ps.FLAVOR_LO, self._ps.FLAVOR_HI
        return sig[lo:hi]

    def pair_difficulty(self, sig_a, sig_b):
        """两 SKU 的判别难度：口味标签区越近越难。"""
        d = l2(self.flavor_region(sig_a), self.flavor_region(sig_b))
        # 归一化到 [0,1]（标签区 8 维、每维最大差约 0.16）
        return max(0.0, min(1.0, 1.0 - d / (0.16 * (8 ** 0.5))))

    def score(self, sku, others):
        """该 SKU 的难度 = 与所有「近似商品」的最大近似度。"""
        if not others:
            return 0.0
        return max(self.pair_difficulty(sku.signature, o.signature) for o in others)
