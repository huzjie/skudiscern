# -*- coding: utf-8 -*-
"""评测基准：把「细粒度判别」做成可复现、skill 单调的完整评测。

三类评测任务，全部确定性、可进 CI：
  1. 属性判别（口味/规格）：AttributeClassifier 在目录上逐条判属性 -> 准确率
  2. 精确 SKU 匹配：SkuMatcher 最近邻命中唯一 sku_id -> Recall@K / MRR
  3. 编码器对比：coarse vs fine vs mock(skill) 三者的属性准确率曲线

判别机制（关键）：判别某个属性时，用「该属性每个候选值的真实视觉区段」作为
原型（由 PackagingSignature 生成），与查询编码对齐。这样细粒度编码器（保留
标签区）能对齐、粗粒度编码器（标签区全零）不能——准确率差异就体现了细粒度
注意力的价值。

核心断言：属性判别准确率随 encoder.skill 单调不减，且 skill=1.0 达到上界、
skill 足够低时退化到随机水平。
"""
from ..catalog.generator import CatalogGenerator
from ..vision.encoder import VisualEncoder
from ..multimodal.fusion import MultimodalFuser
from ..discriminate.classifier import AttributeClassifier
from ..retrieval.index import SkuIndex
from ..eval.metrics import attribute_accuracy, sku_recall_at_k, mrr
from ..text.encoder import TextEncoder


class Benchmark:
    def __init__(self, seed="skudiscern-bench"):
        self.gen = CatalogGenerator()
        self.seed = seed

    # 中文属性名 -> SKU 字段名
    ATTR_FIELD = {"品类": "category", "品牌": "brand", "口味": "flavor", "规格": "spec", "包装": "pack"}

    # 属性 -> 编码器输出里的区段切片（身份区 4 维 + 规格区 8 维 + 口味区 8 维）
    ENC_SLICE = {"规格": (4, 12), "口味": (12, 20)}

    def attribute_benchmark(self, skus, encoder, attribute="口味", n=200):
        """属性级判别基准（纯视觉，细粒度属性用区段原型对齐）。"""
        classifier = AttributeClassifier()
        field = self.ATTR_FIELD.get(attribute, attribute)
        enc_slice = self.ENC_SLICE.get(attribute, (0, 4))
        from ..utils.rng import new_rng
        rng = new_rng(self.seed, salt="attr-" + attribute)
        sampled = rng.sample(skus, min(n, len(skus)))
        preds, truths = [], []
        for s in sampled:
            q = encoder.embed(s.signature)[enc_slice[0]:enc_slice[1]]
            candidates = sorted({getattr(o, field) for o in skus if o.category == s.category})
            protos = []
            for c in candidates:
                # 候选值 -> 真实区段原型（把该属性替换成候选值，其余属性与查询一致）
                proto = self._prototype(s, field, c, attribute)
                protos.append((c, proto))
            preds.append(classifier.classify(q, protos))
            truths.append(getattr(s, field))
        return attribute_accuracy(preds, truths)

    def _prototype(self, s, field, value, attribute):
        """构造候选属性值的真实区段原型（确定性）。"""
        kw = dict(category=s.category, brand=s.brand, flavor=s.flavor, spec=s.spec, pack=s.pack)
        kw[field] = value
        return self.gen.sig.attribute_region(
            kw["category"], kw["brand"], kw["flavor"], kw["spec"], kw["pack"], attribute
        )

    def sku_match_benchmark(self, skus, encoder, n=200, k=1):
        """精确 SKU 匹配基准（视觉嵌入 + 文本嵌入融合）。"""
        fuser = MultimodalFuser()
        text_enc = TextEncoder()

        def fused(s):
            ve = encoder.embed(s.signature)
            te = text_enc.embed_sku(s.title, s.flavor, s.spec)
            return fuser.fuse(ve, te)

        index = SkuIndex()
        for s in skus:
            index.add(s.sku_id, fused(s))
        from ..utils.rng import new_rng
        rng = new_rng(self.seed, salt="match")
        sampled = rng.sample(skus, min(n, len(skus)))
        preds, truths = [], []
        for s in sampled:
            preds.append(index.nearest(fused(s), k=k))
            truths.append(s.sku_id)
        return {
            "recall@%d" % k: sku_recall_at_k(preds, truths, k=k),
            "mrr": mrr(preds, truths),
        }

    def encoder_curve(self, skus, skills=(0.0, 0.25, 0.5, 0.75, 1.0), attribute="口味", n=200):
        """mock 编码器 skill 曲线：返回 [(skill, accuracy)]，应单调不减。"""
        out = []
        for sk in skills:
            enc = VisualEncoder(mode="mock", skill=sk)
            acc = self.attribute_benchmark(skus, enc, attribute=attribute, n=n)
            out.append((sk, acc))
        return out
