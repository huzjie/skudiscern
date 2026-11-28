# -*- coding: utf-8 -*-
import unittest

from skudiscern.catalog.generator import CatalogGenerator
from skudiscern.catalog.image import PackagingSignature


class TestCatalog(unittest.TestCase):
    def setUp(self):
        self.gen = CatalogGenerator()

    def test_deterministic(self):
        a = self.gen.small_catalog()
        b = CatalogGenerator().small_catalog()
        self.assertEqual([s.sku_id for s in a], [s.sku_id for s in b])
        self.assertEqual(a[0].signature, b[0].signature)

    def test_full_enumeration(self):
        skus = self.gen.generate(categories=["饮料"], brands=["清泉"], flavors=["原味", "柠檬"],
                                 specs=["500ml"], packs=["瓶装"])
        self.assertEqual(len(skus), 2)

    def test_signature_dim(self):
        s = self.gen.small_catalog()[0]
        self.assertEqual(len(s.signature), PackagingSignature.DIM)

    def test_flavor_region_only_diff(self):
        # 仅口味不同的两个 SKU，包装向量只应在口味标签区 [40:48) 有差异
        a = self.gen.make_sku("饮料", "清泉", "原味", "500ml", "瓶装")
        b = self.gen.make_sku("饮料", "清泉", "柠檬", "500ml", "瓶装")
        ps = PackagingSignature()
        diff = [i for i in range(ps.DIM) if a.signature[i] != b.signature[i]]
        self.assertTrue(all(ps.FLAVOR_LO <= i < ps.FLAVOR_HI for i in diff))
        self.assertTrue(len(diff) > 0)


if __name__ == "__main__":
    unittest.main()
