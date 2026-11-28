# -*- coding: utf-8 -*-
from setuptools import setup, find_packages

setup(
    name="skudiscern",
    version="1.0.0",
    description="细粒度多模态商品 SKU 判别引擎",
    packages=find_packages(include=["skudiscern", "skudiscern.*"]),
    python_requires=">=3.9",
)
