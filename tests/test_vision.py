# -*- coding: utf-8 -*-
import unittest

from skudiscern.catalog.generator import CatalogGenerator
from skudiscern.vision.encoder import VisualEncoder


class TestVision(unittest.TestCase):
    def setUp(self):
        self.gen = CatalogGenerator()
        self.fine = VisualEncoder(mode="fine")
        self.coarse = VisualEncoder(mode="coarse")

    def test_embed_dims(self):
        s = self.gen.make_sku("饮料", "清泉", "原味", "500ml", "瓶装")
        self.assertEqual(len(self.fine.embed(s.signature)), 20)
        self.assertEqual(len(self.coarse.embed(s.signature)), 20)

    def test_fine_separates_flavor(self):
        a = self.gen.make_sku("饮料", "清泉", "原味", "500ml", "瓶装")
        b = self.gen.make_sku("饮料", "清泉", "柠檬", "500ml", "瓶装")
        ea = self.fine.embed(a.signature)
        eb = self.fine.embed(b.signature)
        self.assertNotEqual(ea, eb)

    def test_mock_monotonic(self):
        s = self.gen.make_sku("饮料", "清泉", "原味", "500ml", "瓶装")
        # mock 编码对同一条签名在 skill=1 时应稳定返回真实标签区（重复多次一致）
        enc = VisualEncoder(mode="mock", skill=1.0)
        self.assertEqual(enc.embed(s.signature), enc.embed(s.signature))


if __name__ == "__main__":
    unittest.main()
