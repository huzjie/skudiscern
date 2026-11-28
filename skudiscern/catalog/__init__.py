# -*- coding: utf-8 -*-
"""商品目录：确定性合成电商 SKU 库。"""
from .schema import SCHEMA, CATEGORIES, BRANDS, FLAVORS, SPECS, PACKS
from .generator import CatalogGenerator, SKU
from .image import PackagingSignature

__all__ = [
    "SCHEMA", "CATEGORIES", "BRANDS", "FLAVORS", "SPECS", "PACKS",
    "CatalogGenerator", "SKU", "PackagingSignature",
]
