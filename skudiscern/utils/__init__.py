# -*- coding: utf-8 -*-
"""工具子包：确定性 RNG、向量运算。"""
from .rng import seed_from, new_rng
from .vector import l2, cosine, normalize, dot

__all__ = ["seed_from", "new_rng", "l2", "cosine", "normalize", "dot"]
