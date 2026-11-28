# -*- coding: utf-8 -*-
"""基准入口：python -m skudiscern.bench"""
from .catalog.generator import CatalogGenerator
from .eval.benchmark import Benchmark
from .vision.encoder import VisualEncoder


def main():
    gen = CatalogGenerator()
    skus = gen.generate(max_sku=500)
    bench = Benchmark()
    fine = VisualEncoder(mode="fine")
    coarse = VisualEncoder(mode="coarse")
    for attr in ("口味", "规格"):
        af = bench.attribute_benchmark(skus, fine, attribute=attr)
        ac = bench.attribute_benchmark(skus, coarse, attribute=attr)
        print(f"{attr}: fine={af:.3f} coarse={ac:.3f}")
    for sk, acc in bench.encoder_curve(skus):
        print(f"skill={sk:.2f} -> {acc:.3f}")


if __name__ == "__main__":
    main()
