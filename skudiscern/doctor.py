# -*- coding: utf-8 -*-
"""doctor 自检：跑通核心链路，逐项报告通过/失败。"""
from .catalog.generator import CatalogGenerator
from .vision.encoder import VisualEncoder
from .eval.benchmark import Benchmark
from .engine.pipeline import Pipeline


def run_checks():
    checks = []
    try:
        gen = CatalogGenerator()
        skus = gen.small_catalog()
        checks.append(("目录生成", True, f"{len(skus)} SKU"))
    except Exception as e:
        checks.append(("目录生成", False, str(e)))

    try:
        bench = Benchmark()
        fine = VisualEncoder(mode="fine")
        coarse = VisualEncoder(mode="coarse")
        skus = gen.small_catalog() if skus else []
        acc_fine = bench.attribute_benchmark(skus, fine, attribute="口味", n=min(50, len(skus)))
        acc_coarse = bench.attribute_benchmark(skus, coarse, attribute="口味", n=min(50, len(skus)))
        ok = acc_fine > acc_coarse
        checks.append(("细粒度 vs 粗粒度", ok, f"fine={acc_fine:.2f} coarse={acc_coarse:.2f}"))
    except Exception as e:
        checks.append(("细粒度 vs 粗粒度", False, str(e)))

    try:
        bench = Benchmark()
        skus = gen.small_catalog() if skus else []
        curve = bench.encoder_curve(skus, skills=(0.0, 0.5, 1.0), n=min(60, len(skus)))
        vals = [a for _, a in curve]
        ok = vals[2] >= vals[1] >= vals[0]
        checks.append(("skill 单调性", ok, f"{vals[0]:.2f} -> {vals[1]:.2f} -> {vals[2]:.2f}"))
    except Exception as e:
        checks.append(("skill 单调性", False, str(e)))

    try:
        pipe = Pipeline().load_catalog(categories=["饮料"], max_sku=100)
        res = pipe.query("清泉 饮料 柠檬 500ml 瓶装", "饮料", "柠檬", "500ml")
        checks.append(("查询匹配", bool(res), f"top1={res[0]['sku_id'] if res else '无'}"))
    except Exception as e:
        checks.append(("查询匹配", False, str(e)))

    return checks


def main():
    ok_all = True
    for name, ok, detail in run_checks():
        mark = "OK" if ok else "FAIL"
        if not ok:
            ok_all = False
        print(f"[{mark}] {name}: {detail}")
    print("doctor:", "ALL PASS" if ok_all else "HAS FAILURE")
    return 0 if ok_all else 1


if __name__ == "__main__":
    raise SystemExit(main())
