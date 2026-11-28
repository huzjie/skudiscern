# -*- coding: utf-8 -*-
import unittest

from skudiscern.catalog.generator import CatalogGenerator
from skudiscern.vision.encoder import VisualEncoder
from skudiscern.retrieval.index import SkuIndex
from skudiscern.retrieval.rerank import Reranker


class TestRetrieval(unittest.TestCase):
    def setUp(self):
        self.gen = CatalogGenerator()
        self.skus = self.gen.generate(categories=["饮料"], brands=["清泉"], flavors=["原味", "柠檬"],
                                      specs=["500ml"], packs=["瓶装"])
        self.index = SkuIndex()
        self.index.build(self.skus, VisualEncoder(mode="fine"))

    def test_nearest_self(self):
        s = self.skus[0]
        top = self.index.nearest(VisualEncoder(mode="fine").embed(s.signature), k=1)
        self.assertEqual(top[0][0], s.sku_id)

    def test_rerank(self):
        reranker = Reranker()
        sku_map = {s.sku_id: s for s in self.skus}
        cands = [(s.sku_id, 0.5) for s in self.skus]
        query_attrs = self.skus[0].attributes
        out = reranker.rerank(cands, sku_map, query_attrs)
        self.assertEqual(out[0][0], self.skus[0].sku_id)


if __name__ == "__main__":
    unittest.main()
