# -*- coding: utf-8 -*-
"""高层 SDK：一行初始化、一行查询，供业务系统直接嵌入。"""
from .engine.pipeline import Pipeline
from .config import load_config


class Skudiscern:
    """细粒度 SKU 判别引擎的便捷封装。

    用法:
        eng = Skudiscern(config_path="config.yaml")
        eng.load(categories=["饮料"])
        result = eng.match("清泉 饮料 柠檬 500ml 瓶装", "饮料", "柠檬", "500ml")
    """

    def __init__(self, config_path=None, config=None):
        cfg = config or load_config(config_path)
        self.pipeline = Pipeline(cfg)

    def load(self, categories=None, max_sku=None):
        self.pipeline.load_catalog(categories=categories, max_sku=max_sku)
        return self

    def match(self, title, category, flavor, spec, pack="瓶装", k=5):
        return self.pipeline.query(title, category, flavor, spec, pack, k=k)

    def attribute(self, attribute="口味", n=200):
        from .eval.benchmark import Benchmark
        bench = Benchmark()
        return bench.attribute_benchmark(self.pipeline.skus, self.pipeline.encoder, attribute=attribute, n=n)
