# -*- coding: utf-8 -*-
"""配置：默认值 + YAML/JSON 覆盖。"""
import os

DEFAULTS = {
    "catalog_seed": "skudiscern-catalog",
    "encoder_mode": "fine",
    "encoder_skill": 1.0,
    "text_dim": 64,
    "fusion_dim": 32,
    "top_k": 5,
    "server": {"host": "127.0.0.1", "port": 8000},
}


def load_config(path=None):
    cfg = dict(DEFAULTS)
    if path and os.path.exists(path):
        import json
        try:
            import yaml
            with open(path, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f) or {}
        except Exception:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
        if data:
            cfg.update(data)
    return cfg
