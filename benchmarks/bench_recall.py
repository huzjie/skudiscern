# -*- coding: utf-8 -*-
"""基准：精确 SKU 匹配 Recall@K / MRR。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skudiscern.catalog.generator import CatalogGenerator
from skudiscern.eval.benchmark import Benchmark
from skudiscern.vision.encoder import VisualEncoder

gen = CatalogGenerator()
skus = gen.generate(categories=["饮料"], max_sku=500)
bench = Benchmark()

for mode in ("coarse", "fine"):
    enc = VisualEncoder(mode=mode)
    res = bench.sku_match_benchmark(skus, enc, n=300, k=5)
    print(f"{mode}: recall@1={res['recall@1']:.3f} mrr={res['mrr']:.3f}")
