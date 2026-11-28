# -*- coding: utf-8 -*-
"""Oracle 编码器：理想（真实标签区）编码，作为评测上界。"""
from ..vision.encoder import VisualEncoder


class OracleEncoder:
    """直接用真实口味标签区编码，代表「完美细粒度注意力」的上界。"""

    def __init__(self):
        self._enc = VisualEncoder(mode="fine", skill=1.0)

    def embed(self, signature):
        return self._enc.embed(signature)
