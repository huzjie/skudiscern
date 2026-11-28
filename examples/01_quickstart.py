# -*- coding: utf-8 -*-
"""01 快速上手：生成目录 + 跑一次属性判别。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skudiscern.catalog.generator import CatalogGenerator
from skudiscern.eval.benchmark import Benchmark
from skudiscern.vision.encoder import VisualEncoder

gen = CatalogGenerator()
skus = gen.generate(categories=["饮料"], brands=["清泉"], flavors=["原味", "柠檬", "蜜桃"],
                    specs=["500ml"], packs=["瓶装"])
print(f"目录: {len(skus)} SKU")
for s in skus:
    print(" ", s.sku_id, s.title)

bench = Benchmark()
fine = VisualEncoder(mode="fine")
coarse = VisualEncoder(mode="coarse")
print("口味判别 fine=%.3f coarse=%.3f" % (
    bench.attribute_benchmark(skus, fine, attribute="口味", n=40),
    bench.attribute_benchmark(skus, coarse, attribute="口味", n=40),
))
