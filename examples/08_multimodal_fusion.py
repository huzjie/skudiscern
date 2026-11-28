# -*- coding: utf-8 -*-
"""08 多模态融合：展示视觉+文本融合前后，联合表征如何互补。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skudiscern.catalog.generator import CatalogGenerator
from skudiscern.vision.encoder import VisualEncoder
from skudiscern.text.encoder import TextEncoder
from skudiscern.multimodal.fusion import MultimodalFuser

gen = CatalogGenerator()
a = gen.make_sku("饮料", "清泉", "原味", "500ml", "瓶装")
b = gen.make_sku("饮料", "清泉", "柠檬", "500ml", "瓶装")

ve = VisualEncoder(mode="fine")
te = TextEncoder()
fu = MultimodalFuser()

for name, s in [("原味", a), ("柠檬", b)]:
    fused = fu.fuse(ve.embed(s.signature), te.embed_sku(s.title, s.flavor, s.spec))
    print(f"{name}: 视觉维度={len(ve.embed(s.signature))} 文本维度={len(te.embed_sku(s.title, s.flavor, s.spec))} 融合维度={len(fused)}")
