# -*- coding: utf-8 -*-
import unittest

from skudiscern.catalog.generator import CatalogGenerator
from skudiscern.difficulty.scorer import DifficultyScorer
from skudiscern.difficulty.curriculum import Curriculum


class TestDifficulty(unittest.TestCase):
    def setUp(self):
        self.gen = CatalogGenerator()

    def test_identical_pair_easy(self):
        a = self.gen.make_sku("饮料", "清泉", "原味", "500ml", "瓶装")
        b = self.gen.make_sku("饮料", "清泉", "原味", "500ml", "瓶装")
        scorer = DifficultyScorer()
        self.assertAlmostEqual(scorer.pair_difficulty(a.signature, b.signature), 1.0)

    def test_curriculum_order(self):
        skus = self.gen.generate(categories=["饮料"], brands=["清泉"], flavors=["原味", "柠檬", "蜜桃"],
                                 specs=["500ml"], packs=["瓶装"])
        cur = Curriculum()
        ordered = cur.order(skus)
        diffs = [d for _, d in ordered]
        self.assertEqual(len(diffs), len(skus))
        self.assertTrue(all(0.0 <= d <= 1.0 for d in diffs))


if __name__ == "__main__":
    unittest.main()
