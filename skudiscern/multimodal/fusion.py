# -*- coding: utf-8 -*-
"""多模态融合器：视觉 + 文本 -> 共享空间联合表征。

做法：对视觉嵌入、文本嵌入分别做确定性线性投影（md5 派生投影矩阵）到同一
维度，再做加权拼接。视觉分支给口味/规格判别信号，文本分支给品牌/品类/口味
词面的判别信号，二者互补——这正是「多模态」比「纯视觉」或「纯文本」更稳的
原因：即使包装标签被遮挡（视觉信号弱），文本词面仍可兜底。
"""
import math
from ..utils.rng import new_rng


class MultimodalFuser:
    def __init__(self, out_dim=32, seed="skudiscern-fusion"):
        self.out_dim = out_dim
        self.seed = seed

    def _project(self, vec, salt):
        rng = new_rng(self.seed, salt=salt)
        in_dim = len(vec)
        out = []
        for j in range(self.out_dim):
            w = [rng.uniform(-1, 1) for _ in range(in_dim)]
            out.append(sum(a * b for a, b in zip(w, vec)))
        norm = math.sqrt(sum(x * x for x in out))
        if norm == 0:
            return out
        return [x / norm for x in out]

    def fuse(self, visual_emb, text_emb, weight_visual=0.5):
        """视觉嵌入 + 文本嵌入 -> 联合向量（out_dim * 2 维，拼接）。"""
        pv = self._project(visual_emb, salt="vis")
        pt = self._project(text_emb, salt="txt")
        # 拼接时按权重缩放，让调用方可调视觉/文本侧重
        return [weight_visual * x for x in pv] + [(1 - weight_visual) * x for x in pt]
