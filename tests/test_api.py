# -*- coding: utf-8 -*-
import unittest

from skudiscern.engine.pipeline import Pipeline


class TestApi(unittest.TestCase):
    """HTTP 层只是对 pipeline 查询结果的 JSON 包装，这里直接验证业务逻辑。"""

    @classmethod
    def setUpClass(cls):
        cls.pipe = Pipeline().load_catalog(categories=["饮料"], max_sku=50)

    def test_query_business_logic(self):
        data = {"title": "清泉 饮料 柠檬 500ml 瓶装", "category": "饮料",
                "flavor": "柠檬", "spec": "500ml", "pack": "瓶装"}
        res = self.pipe.query(**data, k=2)
        self.assertTrue(res)
        self.assertEqual(res[0]["sku"].flavor, "柠檬")
        self.assertEqual(res[0]["sku"].spec, "500ml")

    def test_catalog_size(self):
        self.assertGreater(len(self.pipe.skus), 0)


if __name__ == "__main__":
    unittest.main()
