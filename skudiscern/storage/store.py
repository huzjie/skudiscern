# -*- coding: utf-8 -*-
"""JSON 持久化：目录、索引、评测结果落盘与加载。"""
import json
import os


class JsonStore:
    def __init__(self, path):
        self.path = path

    def save(self, obj):
        d = os.path.dirname(self.path)
        if d:
            os.makedirs(d, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False, indent=2)

    def load(self):
        if not os.path.exists(self.path):
            return None
        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)
