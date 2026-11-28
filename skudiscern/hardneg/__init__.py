# -*- coding: utf-8 -*-
"""困难负样本挖掘 + 对比学习。"""
from .miner import HardNegativeMiner
from .contrastive import ContrastiveLearner

__all__ = ["HardNegativeMiner", "ContrastiveLearner"]
