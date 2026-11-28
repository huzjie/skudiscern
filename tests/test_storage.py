# -*- coding: utf-8 -*-
import os
import tempfile
import unittest

from skudiscern.storage.store import JsonStore


class TestStorage(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "x.json")
            store = JsonStore(path)
            obj = {"a": 1, "b": "你好"}
            store.save(obj)
            self.assertEqual(store.load(), obj)


if __name__ == "__main__":
    unittest.main()
