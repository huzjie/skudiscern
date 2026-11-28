# -*- coding: utf-8 -*-
"""课程学习：按难度从易到难排序，供训练/评测的「先易后难」调度。"""
from .scorer import DifficultyScorer


class Curriculum:
    def __init__(self):
        self.scorer = DifficultyScorer()

    def order(self, skus):
        """返回按难度升序排列的 [(sku, difficulty)]。"""
        scored = []
        for i, s in enumerate(skus):
            others = skus[:i] + skus[i + 1:]
            scored.append((s, self.scorer.score(s, others)))
        scored.sort(key=lambda x: x[1])
        return scored
