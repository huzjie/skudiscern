# -*- coding: utf-8 -*-
import unittest

from skudiscern.engine.pipeline import Pipeline


class TestPipeline(unittest.TestCase):
    def test_load_and_query(self):
        pipe = Pipeline().load_catalog(categories=["饮料"], max_sku=100)
        self.assertGreater(len(pipe.skus), 0)
        res = pipe.query("清泉 饮料 柠檬 500ml 瓶装", "饮料", "柠檬", "500ml", "瓶装", k=3)
        self.assertTrue(res)
        # top1 的口味应为柠檬（细粒度判别有效）
        self.assertEqual(res[0]["sku"].flavor, "柠檬")
        self.assertEqual(res[0]["sku"].spec, "500ml")


if __name__ == "__main__":
    unittest.main()
