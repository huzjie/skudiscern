# -*- coding: utf-8 -*-
"""基准：不同编码器的属性判别准确率对比。"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skudiscern.catalog.generator import CatalogGenerator
from skudiscern.eval.benchmark import Benchmark
from skudiscern.vision.encoder import VisualEncoder

gen = CatalogGenerator()
skus = gen.generate(categories=["饮料", "洗护"], max_sku=800)
bench = Benchmark()

for attr in ("口味", "规格"):
    for mode in ("coarse", "fine"):
        enc = VisualEncoder(mode=mode)
        t = time.time()
        acc = bench.attribute_benchmark(skus, enc, attribute=attr, n=300)
        print(f"{attr:4s} {mode:6s} 准确率={acc:.3f}  耗时={time.time()-t:.2f}s")

print("skill 曲线:")
for sk, acc in bench.encoder_curve(skus, skills=(0.0, 0.25, 0.5, 0.75, 1.0), n=300):
    print(f"  skill={sk:.2f} -> {acc:.3f}")
