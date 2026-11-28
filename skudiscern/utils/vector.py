# -*- coding: utf-8 -*-
"""向量运算：L2、余弦、归一化、点积。零依赖纯 Python。"""
import math


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def l2(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def normalize(v):
    n = math.sqrt(sum(x * x for x in v))
    if n == 0:
        return list(v)
    return [x / n for x in v]


def cosine(a, b):
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        return 0.0
    return dot(a, b) / (na * nb)
