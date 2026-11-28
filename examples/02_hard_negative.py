# -*- coding: utf-8 -*-
"""02 困难负样本：找出「仅口味不同」的近似 SKU 对。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skudiscern.catalog.generator import CatalogGenerator
from skudiscern.hardneg.miner import HardNegativeMiner
from skudiscern.vision.encoder import VisualEncoder

gen = CatalogGenerator()
skus = gen.generate(categories=["洗护"], brands=["柔丝"], flavors=["薰衣草", "茉莉", "玫瑰"],
                    specs=["500ml"], packs=["瓶装"])
miner = HardNegativeMiner(encoder=VisualEncoder(mode="fine"))
pairs = miner.mine(skus)
print(f"困难负样本对: {len(pairs)}")
for a, b in pairs[:5]:
    print(f"  {a.flavor} <-> {b.flavor}")
