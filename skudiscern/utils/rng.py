# -*- coding: utf-8 -*-
"""确定性随机数：任何运行、任何机器上给定 (key, salt) 都得到完全相同的序列。

这是整个项目「可复现评测」的根基：商品库生成、视觉签名、mock 模型、评测抽样
全部由 md5 派生的 seed 驱动，逐位可复现。
"""
import hashlib
import random


def seed_from(key) -> int:
    """把任意 key 稳定映射到一个 64 位整数种子（md5 前 8 字节）。"""
    if isinstance(key, int):
        return key
    if not isinstance(key, str):
        key = repr(key)
    return int.from_bytes(hashlib.md5(key.encode("utf-8")).digest()[:8], "big")


def new_rng(key, salt=""):
    """给定 (key, salt) 返回一个确定性 random.Random 实例。"""
    return random.Random(seed_from(str(key) + "::" + str(salt)))
