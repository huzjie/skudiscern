# -*- coding: utf-8 -*-
import unittest

from skudiscern.catalog.generator import CatalogGenerator
from skudiscern.eval.benchmark import Benchmark
from skudiscern.vision.encoder import VisualEncoder


class TestDiscriminate(unittest.TestCase):
    def setUp(self):
        self.gen = CatalogGenerator()
        self.skus = self.gen.small_catalog()
        self.bench = Benchmark()

    def test_fine_beats_coarse(self):
        fine = VisualEncoder(mode="fine")
        coarse = VisualEncoder(mode="coarse")
        af = self.bench.attribute_benchmark(self.skus, fine, attribute="口味", n=60)
        ac = self.bench.attribute_benchmark(self.skus, coarse, attribute="口味", n=60)
        self.assertGreater(af, ac)

    def test_skill_monotonic(self):
        curve = self.bench.encoder_curve(self.skus, skills=(0.0, 0.25, 0.5, 0.75, 1.0), n=80)
        vals = [a for _, a in curve]
        for i in range(len(vals) - 1):
            self.assertGreaterEqual(vals[i + 1], vals[i] - 0.05)
        self.assertGreater(vals[-1], vals[0] + 0.1)

    def test_sku_match(self):
        fine = VisualEncoder(mode="fine")
        res = self.bench.sku_match_benchmark(self.skus, fine, n=60, k=1)
        self.assertGreater(res["recall@1"], 0.5)


if __name__ == "__main__":
    unittest.main()
