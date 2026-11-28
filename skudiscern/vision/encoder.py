# -*- coding: utf-8 -*-
"""视觉编码器：粗粒度 vs 细粒度 + 用于 skill 曲线的 mock 后端。

三种模式，对应本项目最核心的「细粒度判别」主张：

  - "coarse"：保留「主体设计区 [0:32)」的分块均值作为身份信息，但对「规格区
    [32:40) + 口味标签区 [40:48)」输出全零——模拟 CLIP/ViT 全局池化把包装近似
    商品的小标签差异抹平，导致口味/香型/规格这类细粒度属性退化到随机猜测。

  - "fine"：在身份信息之外，完整保留细粒度区 [32:48) 的真实值——能稳定区分
    「原味 vs 清香」「500ml vs 1L」。

  - "mock"：带 skill 参数的确定性后端。skill 越高，越大概率返回真实细粒度区，
    否则返回该签名派生的随机标签区（模拟「没看清标签」）。

三种模式统一输出 20 维：身份区(4 维主体块均值) + 标签区(16 维)。
"""
import math
from ..utils.rng import new_rng
from ..catalog.image import PackagingSignature


class VisualEncoder:
    FINE_LO = 32
    FINE_HI = 48
    OUT_DIM = 20  # 4 (身份块均值) + 16 (标签区)

    def __init__(self, mode="fine", skill=1.0, seed="skudiscern-visual"):
        if mode not in ("coarse", "fine", "mock"):
            raise ValueError(f"未知模式: {mode}")
        self.mode = mode
        self.skill = skill
        self.seed = seed

    @staticmethod
    def _norm(v):
        n = math.sqrt(sum(x * x for x in v))
        if n == 0:
            return list(v)
        return [x / n for x in v]

    def _identity(self, sig):
        # 身份区：主体设计区 [0:32) 的 4 块均值（捕获品牌/品类/包装）
        return [sum(sig[i * 8:(i + 1) * 8]) / 8 for i in range(4)]

    def _label(self, sig):
        return sig[self.FINE_LO:self.FINE_HI]

    def embed(self, signature):
        if self.mode == "coarse":
            return self._coarse(signature)
        if self.mode == "fine":
            return self._fine(signature)
        return self._mock(signature)

    def _coarse(self, sig):
        # 粗粒度：身份区 + 标签区全零（没有细粒度信号）
        return self._norm(self._identity(sig) + [0.0] * (self.FINE_HI - self.FINE_LO))

    def _fine(self, sig):
        # 细粒度：身份区 + 真实标签区
        return self._norm(self._identity(sig) + self._label(sig))

    def _mock(self, sig):
        # skill 概率返回真实标签区，否则该签名派生的随机标签区。
        # 回退 keyed on 完整签名 + seed，保证确定性且跨实例可复现。
        rng = new_rng(self.seed, salt="mock|" + "|".join("%.6f" % v for v in sig))
        if rng.random() < self.skill:
            label = self._label(sig)
        else:
            label = [rng.uniform(-0.08, 0.08) for _ in range(self.FINE_HI - self.FINE_LO)]
        return self._norm(self._identity(sig) + label)
