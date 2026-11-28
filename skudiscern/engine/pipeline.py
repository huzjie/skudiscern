# -*- coding: utf-8 -*-
"""端到端流水线：目录生成 -> 索引构建 -> 查询匹配 -> 结果解释。

这是给「填配置就能跑」准备的统一入口：给定一个查询商品（标题 + 属性），
返回命中的 SKU、候选排序和判别依据。
"""
from ..catalog.generator import CatalogGenerator
from ..vision.encoder import VisualEncoder
from ..text.encoder import TextEncoder
from ..multimodal.fusion import MultimodalFuser
from ..retrieval.index import SkuIndex
from ..retrieval.rerank import Reranker
from ..discriminate.classifier import AttributeClassifier


class Pipeline:
    def __init__(self, config=None):
        cfg = config or {}
        self.gen = CatalogGenerator(seed=cfg.get("catalog_seed", "skudiscern-catalog"))
        self.encoder = VisualEncoder(
            mode=cfg.get("encoder_mode", "fine"),
            skill=cfg.get("encoder_skill", 1.0),
        )
        self.text_enc = TextEncoder(dim=cfg.get("text_dim", 64))
        self.fuser = MultimodalFuser(out_dim=cfg.get("fusion_dim", 32))
        self.classifier = AttributeClassifier()
        self.reranker = Reranker()
        self.skus = []
        self.index = SkuIndex()
        self._sku_map = {}

    def load_catalog(self, categories=None, max_sku=None):
        self.skus = self.gen.generate(categories=categories, max_sku=max_sku)
        for s in self.skus:
            self.index.add(s.sku_id, self._fused(s))
        self._sku_map = {s.sku_id: s for s in self.skus}
        return self

    def _fused(self, s):
        ve = self.encoder.embed(s.signature)
        te = self.text_enc.embed_sku(s.title, s.flavor, s.spec)
        return self.fuser.fuse(ve, te)

    def query(self, title, category, flavor, spec, pack="瓶装", k=5, rerank=True):
        """查询入口：构造查询 SKU 表征并返回 Top-K 匹配。

        语义：查询时「品牌」通常未知，故视觉侧只保留细粒度标签区（规格+口味，
        即已知属性），品牌等身份信息靠文本标题兜底——体现多模态互补。
        """
        q_sig = self.gen.sig.signature(category, "", flavor, spec, pack)
        ve = self.encoder.embed(q_sig)
        # 查询时品牌未知：身份区(前4维)置零，只保留规格区+口味区细粒度信号
        if self.encoder.mode == "fine":
            ve = [0.0, 0.0, 0.0, 0.0] + list(ve[4:])
        te = self.text_enc.embed_sku(title, flavor, spec)
        emb = self.fuser.fuse(ve, te)
        candidates = self.index.nearest(emb, k=max(k * 2, k))
        if rerank:
            attrs = {"品类": category, "口味": flavor, "规格": spec, "包装": pack}
            candidates = self.reranker.rerank(candidates, self._sku_map, attrs)
        return [{"sku_id": sid, "score": round(s, 6), "sku": self._sku_map.get(sid)} for sid, s in candidates[:k]]
