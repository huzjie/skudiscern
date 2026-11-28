# -*- coding: utf-8 -*-
"""04 端到端查询：给定商品信息，命中精确 SKU。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skudiscern.engine.pipeline import Pipeline

pipe = Pipeline().load_catalog(categories=["饮料"], max_sku=200)
res = pipe.query("清泉 饮料 柠檬 500ml 瓶装", "饮料", "柠檬", "500ml", "瓶装", k=3)
print("查询: 清泉 饮料 柠檬 500ml 瓶装")
for r in res:
    print(f"  {r['sku_id']}  {r['score']:.4f}  {r['sku'].title}")
