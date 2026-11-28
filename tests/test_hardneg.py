# -*- coding: utf-8 -*-
import unittest

from skudiscern.catalog.generator import CatalogGenerator
from skudiscern.hardneg.miner import HardNegativeMiner
from skudiscern.hardneg.contrastive import ContrastiveLearner
from skudiscern.catalog.image import PackagingSignature


class TestHardNeg(unittest.TestCase):
    def setUp(self):
        self.gen = CatalogGenerator()
        self.miner = HardNegativeMiner()

    def test_is_hard_pair(self):
        a = self.gen.make_sku("饮料", "清泉", "原味", "500ml", "瓶装")
        b = self.gen.make_sku("饮料", "清泉", "柠檬", "500ml", "瓶装")
        c = self.gen.make_sku("饮料", "悦活", "原味", "500ml", "瓶装")
        self.assertTrue(self.miner.is_hard_pair(a, b))
        self.assertFalse(self.miner.is_hard_pair(a, c))

    def test_mine(self):
        skus = self.gen.generate(categories=["饮料"], brands=["清泉"], flavors=["原味", "柠檬", "蜜桃"],
                                 specs=["500ml"], packs=["瓶装"])
        pairs = self.miner.mine(skus)
        self.assertEqual(len(pairs), 3)

    def test_contrastive_focus(self):
        ps = PackagingSignature()
        anchor = ps.signature("饮料", "清泉", "原味", "500ml", "瓶装")
        pos = ps.signature("饮料", "清泉", "原味", "500ml", "瓶装")
        neg = ps.signature("饮料", "清泉", "柠檬", "500ml", "瓶装")
        learner = ContrastiveLearner(dim=64, lr=1.0, epochs=300)
        learner.train(anchor, pos, neg)
        # 收敛后注意力应聚焦口味标签区 [40:48)
        self.assertGreater(learner.focus_on(40, 48), learner.focus_on(0, 32))


if __name__ == "__main__":
    unittest.main()
