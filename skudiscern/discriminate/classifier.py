# -*- coding: utf-8 -*-
"""属性级判别器：给定商品视觉表征，判别「口味/规格/品牌」等单一属性。

细粒度判别的关键主张：不要直接判「这个 SKU 是哪一个」（候选空间巨大且稀疏），
而是逐属性判别——先判品类，再判品牌，再判口味，再判规格。每一级都在一个小
候选集里做最近邻，准确率与可解释性都更好。

判别机制（核心）：对每个候选属性值，用「该属性值的真实视觉签名区段」作为原型，
与查询编码做余弦最近邻。这样细粒度编码器（保留标签区）能对齐、粗粒度编码器
（丢失标签区）不能——这正是「细粒度注意力」的价值所在。
"""
from ..utils.vector import cosine


class AttributeClassifier:
    def __init__(self, seed="skudiscern-classifier"):
        self.seed = seed

    def classify(self, query_emb, candidate_prototypes):
        """candidate_prototypes: list[(value, prototype_emb)]，返回相似度最高的 value。"""
        best, best_s = None, -2.0
        for value, emb in candidate_prototypes:
            s = cosine(query_emb, emb)
            if s > best_s:
                best, best_s = value, s
        return best
