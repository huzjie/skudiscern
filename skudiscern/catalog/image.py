# -*- coding: utf-8 -*-
"""包装视觉签名：把 SKU 的五个属性编码成一条确定性的「包装特征向量」。

这是本项目最核心的技术建模——它模拟了真实电商里「包装近似商品」的视觉规律：

  包装向量共 64 维，分区如下：
    [0:32)  主体设计区  —— 只取决于 (品类, 品牌, 包装)，幅值大，跨品牌差异明显
    [32:40) 规格标记区  —— 只取决于 规格，幅值中等
    [40:48) 口味标签区  —— 只取决于 口味/香型，幅值很小（细粒度信号所在）
    [48:64) 纹理噪声区  —— 逐 SKU 确定性纹理，与语义无关

  关键点：两个 SKU 若只有「口味」不同，它们的包装向量只在 [40:48) 这 8 维有
  微小差异（其余 56 维完全一致）。这正好复现了「原味 vs 清香」这种包装近似、
  肉眼几乎无法区分的细粒度判别难题：通用 VLM 的全局池化会把 8/64 的信号稀释到
  噪声以下，而细粒度编码器聚焦标签区就能稳稳区分。
"""
from ..utils.rng import new_rng


class PackagingSignature:
    """把 SKU 属性转成 64 维包装视觉签名（确定性）。"""

    DIM = 64
    BASE = 32       # 主体设计区宽度
    SPEC_LO = 32    # 规格区起始
    FLAVOR_LO = 40  # 口味标签区起始
    FLAVOR_HI = 48  # 口味标签区结束
    TEXTURE_LO = 48

    def __init__(self, seed="skudiscern-packaging"):
        self.seed = seed

    def signature(self, category, brand, flavor, spec, pack):
        """返回 64 维 list[float]。"""
        rng = new_rng(self.seed, salt="|".join([category, brand, pack]))
        base = [rng.uniform(-1.0, 1.0) for _ in range(self.BASE)]

        # 规格区：幅值中等，显著但非细微
        rng2 = new_rng(self.seed, salt="spec|" + spec)
        spec_part = [rng2.uniform(-0.5, 0.5) for _ in range(self.SPEC_LO, self.FLAVOR_LO)]

        # 口味标签区：幅值很小，是「细粒度」信号所在
        rng3 = new_rng(self.seed, salt="flavor|" + category + "|" + flavor)
        flavor_part = [rng3.uniform(-0.08, 0.08) for _ in range(self.FLAVOR_LO, self.FLAVOR_HI)]

        # 纹理噪声区：同品类共享底纹（只依赖品类，与口味/规格/品牌/包装无关），
        # 保证「仅口味不同 -> 只在标签区有差异」这一核心性质成立。
        rng4 = new_rng(self.seed, salt="tex|" + category)
        tex_part = [rng4.uniform(-0.2, 0.2) for _ in range(self.TEXTURE_LO, self.DIM)]

        sig = base + spec_part + flavor_part + tex_part
        assert len(sig) == self.DIM
        return sig

    def attribute_region(self, category, brand, flavor, spec, pack, attribute):
        """返回某个属性的真实区段（未归一化），用于判别器的候选原型。

        - 口味  -> [40:48) 口味标签区
        - 规格  -> [32:40) 规格标记区
        - 其余  -> [0:32)  主体设计区（品牌/品类/包装，粗粒度）
        """
        sig = self.signature(category, brand, flavor, spec, pack)
        if attribute == "口味":
            return sig[self.FLAVOR_LO:self.FLAVOR_HI]
        if attribute == "规格":
            return sig[self.SPEC_LO:self.FLAVOR_LO]
        return sig[:self.BASE]
