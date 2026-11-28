# -*- coding: utf-8 -*-
"""文本编码器：把商品标题/属性转成确定性嵌入向量。

零依赖实现：中文按二元组分词 + 特征哈希到固定维向量，再做 L2 归一化。
口味/规格等关键属性的 token 会被单独加权重（属性感知），
保证「原味 vs 清香」这类文本上的细粒度差异不被平均掉。
"""
import math
from ..utils.rng import seed_from


class TextEncoder:
    def __init__(self, dim=64, seed="skudiscern-text"):
        self.dim = dim
        self.seed = seed

    def _hash(self, token, i):
        # 确定性双哈希：token -> 第 i 个维度的符号 + 幅值
        h = seed_from(token + "#" + str(i))
        sign = 1.0 if (h & 1) == 0 else -1.0
        mag = ((h >> 1) % 1000) / 1000.0
        return sign * mag

    def _bigrams(self, text):
        text = text.replace(" ", "")
        if len(text) <= 1:
            return [text] if text else []
        return [text[i:i + 2] for i in range(len(text) - 1)]

    def embed(self, text, key_tokens=None):
        """text -> dim 维向量；key_tokens 里的 token 会乘 3 倍权重（属性感知）。"""
        vec = [0.0] * self.dim
        grams = self._bigrams(text)
        if not grams:
            return vec
        for g in grams:
            w = 3.0 if (key_tokens and g in key_tokens) else 1.0
            for i in range(self.dim):
                vec[i] += w * self._hash(g, i)
        norm = math.sqrt(sum(x * x for x in vec))
        if norm == 0:
            return vec
        return [x / norm for x in vec]

    def embed_sku(self, title, flavor, spec):
        """商品标题嵌入，口味与规格作为关键 token 加强。"""
        key = list(self._bigrams(flavor)) + list(self._bigrams(spec))
        return self.embed(title, key_tokens=key)
