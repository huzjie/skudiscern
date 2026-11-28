# -*- coding: utf-8 -*-
"""03 对比学习：学出「聚焦口味标签区」的注意力权重。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skudiscern.catalog.image import PackagingSignature
from skudiscern.hardneg.contrastive import ContrastiveLearner

ps = PackagingSignature()
anchor = ps.signature("饮料", "清泉", "原味", "500ml", "瓶装")
pos = ps.signature("饮料", "清泉", "原味", "500ml", "瓶装")
neg = ps.signature("饮料", "清泉", "柠檬", "500ml", "瓶装")

learner = ContrastiveLearner(dim=64, lr=1.0, epochs=300)
losses = learner.train(anchor, pos, neg)
print(f"分离度: {losses[0]:.4f} -> {losses[-1]:.4f}")
print(f"注意力聚焦口味标签区[40:48): {learner.focus_on(40, 48):.2%}")
print(f"注意力在主体设计区[0:32): {learner.focus_on(0, 32):.2%}")
