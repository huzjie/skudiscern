# -*- coding: utf-8 -*-
"""命令行入口。"""
import argparse

from .doctor import main as doctor_main
from .engine.pipeline import Pipeline
from .eval.benchmark import Benchmark
from .vision.encoder import VisualEncoder
from .catalog.generator import CatalogGenerator


def cmd_doctor(_):
    return doctor_main()


def cmd_catalog(args):
    gen = CatalogGenerator()
    skus = gen.generate(categories=args.categories or None, max_sku=args.max_sku)
    for s in skus[:args.limit]:
        print(f"{s.sku_id}  {s.title}")
    print(f"共 {len(skus)} SKU")
    return 0


def cmd_query(args):
    pipe = Pipeline().load_catalog(categories=args.categories or None, max_sku=args.max_sku or 500)
    for r in pipe.query(args.title, args.category, args.flavor, args.spec, args.pack, k=args.k):
        print(f"{r['sku_id']}  {r['score']:.4f}  {r['sku'].title}")
    return 0


def cmd_bench(args):
    gen = CatalogGenerator()
    skus = gen.generate(categories=args.categories or None, max_sku=args.max_sku or 500)
    bench = Benchmark()
    fine = VisualEncoder(mode="fine")
    coarse = VisualEncoder(mode="coarse")
    for attr in ("口味", "规格"):
        af = bench.attribute_benchmark(skus, fine, attribute=attr)
        ac = bench.attribute_benchmark(skus, coarse, attribute=attr)
        print(f"{attr} 判别: fine={af:.3f} coarse={ac:.3f}")
    curve = bench.encoder_curve(skus)
    print("skill 曲线:", ", ".join(f"{sk:.2f}->{a:.3f}" for sk, a in curve))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="skudiscern", description="细粒度多模态商品 SKU 判别引擎")
    sub = ap.add_subparsers(dest="cmd")

    sub.add_parser("doctor")
    p_cat = sub.add_parser("catalog", help="生成目录")
    p_cat.add_argument("--categories", nargs="*")
    p_cat.add_argument("--max-sku", type=int)
    p_cat.add_argument("--limit", type=int, default=20)
    p_q = sub.add_parser("query", help="查询匹配")
    p_q.add_argument("--title", default="清泉 饮料 柠檬 500ml 瓶装")
    p_q.add_argument("--category", default="饮料")
    p_q.add_argument("--flavor", default="柠檬")
    p_q.add_argument("--spec", default="500ml")
    p_q.add_argument("--pack", default="瓶装")
    p_q.add_argument("--categories", nargs="*")
    p_q.add_argument("--max-sku", type=int)
    p_q.add_argument("--k", type=int, default=5)
    p_b = sub.add_parser("bench", help="评测基准")
    p_b.add_argument("--categories", nargs="*")
    p_b.add_argument("--max-sku", type=int)

    args = ap.parse_args(argv)
    if args.cmd == "doctor" or args.cmd is None:
        return cmd_doctor(args)
    if args.cmd == "catalog":
        return cmd_catalog(args)
    if args.cmd == "query":
        return cmd_query(args)
    if args.cmd == "bench":
        return cmd_bench(args)
    ap.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
