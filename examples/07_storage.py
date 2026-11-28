# -*- coding: utf-8 -*-
"""07 JSON 持久化：目录导出 / 加载。"""
import sys, os, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skudiscern.catalog.generator import CatalogGenerator
from skudiscern.storage.store import JsonStore

gen = CatalogGenerator()
skus = gen.generate(categories=["饮料"], brands=["清泉"], flavors=["原味", "柠檬"],
                    specs=["500ml"], packs=["瓶装"])

path = os.path.join(tempfile.gettempdir(), "skudiscern_catalog.json")
store = JsonStore(path)
store.save([{"sku_id": s.sku_id, "title": s.title, "attrs": s.attributes} for s in skus])
loaded = store.load()
print(f"已导出 {len(loaded)} SKU 到 {path}")
print("加载示例:", loaded[0])
