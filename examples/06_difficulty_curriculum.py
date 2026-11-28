# -*- coding: utf-8 -*-
"""06 难度评分 + 课程学习：把近似 SKU 按判别难度排序。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skudiscern.catalog.generator import CatalogGenerator
from skudiscern.difficulty.curriculum import Curriculum

gen = CatalogGenerator()
skus = gen.generate(categories=["饮料"], brands=["清泉"], flavors=["原味", "柠檬", "蜜桃", "青柠"],
                    specs=["500ml"], packs=["瓶装"])

cur = Curriculum()
for s, d in cur.order(skus):
    print(f"难度={d:.3f}  {s.sku_id}  {s.title}")
