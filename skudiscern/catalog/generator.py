# -*- coding: utf-8 -*-
"""确定性合成商品目录生成器。

给定一个品类子集，枚举品牌 × 口味 × 规格 × 包装的组合，每个组合生成一个
SKU 对象（含完整属性 + 文本 + 视觉签名）。全程 md5 派生 RNG，逐位可复现。
"""
from dataclasses import dataclass, field
from ..utils.rng import new_rng, seed_from
from .schema import BRANDS, FLAVORS, SPECS, PACKS
from .image import PackagingSignature


@dataclass
class SKU:
    sku_id: str
    category: str
    brand: str
    flavor: str
    spec: str
    pack: str
    title: str
    signature: list = field(repr=False)

    @property
    def attributes(self):
        return {
            "品类": self.category,
            "品牌": self.brand,
            "口味": self.flavor,
            "规格": self.spec,
            "包装": self.pack,
        }

    def __hash__(self):
        return hash(self.sku_id)


class CatalogGenerator:
    def __init__(self, seed="skudiscern-catalog", signature_seed="skudiscern-packaging"):
        self.seed = seed
        self.sig = PackagingSignature(seed=signature_seed)

    def _sku_id(self, category, brand, flavor, spec, pack):
        rng = new_rng(self.seed, salt="id|" + "|".join([category, brand, flavor, spec, pack]))
        return "SKU-" + "%06d" % rng.randint(0, 999999)

    def make_sku(self, category, brand, flavor, spec, pack):
        sig = self.sig.signature(category, brand, flavor, spec, pack)
        title = f"{brand} {category} {flavor} {spec} {pack}"
        return SKU(
            sku_id=self._sku_id(category, brand, flavor, spec, pack),
            category=category, brand=brand, flavor=flavor,
            spec=spec, pack=pack, title=title, signature=sig,
        )

    def generate(self, categories=None, brands=None, flavors=None, specs=None, packs=None, max_sku=None):
        """枚举组合生成 SKU 列表。返回 list[SKU]，确定性有序。"""
        cats = categories or list(BRANDS.keys())
        out = []
        for cat in cats:
            for brand in (brands or BRANDS[cat]):
                for flavor in (flavors or FLAVORS[cat]):
                    for spec in (specs or SPECS):
                        for pack in (packs or PACKS):
                            out.append(self.make_sku(cat, brand, flavor, spec, pack))
        if max_sku is not None and len(out) > max_sku:
            rng = new_rng(self.seed, salt="trim")
            out = rng.sample(out, max_sku)
        return out

    def small_catalog(self):
        """一个可控的小目录：2 品牌 × 4 口味 × 1 规格 × 1 包装 = 8 SKU。"""
        cats = list(BRANDS.keys())
        out = []
        for cat in cats:
            out += self.generate(
                categories=[cat],
                brands=BRANDS[cat][:2],
                flavors=FLAVORS[cat][:4],
                specs=SPECS[:1],
                packs=PACKS[:1],
            )
        return out
