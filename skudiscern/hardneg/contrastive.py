# -*- coding: utf-8 -*-
"""对比学习：学一个「聚焦口味标签区」的注意力权重。

可复现的核心干货：给定 anchor（某个 SKU 的包装签名）+ 困难负样本（仅口味
不同的近似 SKU），用**判别式对比目标**——最大化 anchor 与负样本的加权平方差
——对一组注意力权重做确定性梯度上升。

为什么这能「自动发现」标签区：anchor 与负样本只在口味标签区 [40:48) 有差异
（其余 56 维完全一致），因此逐维平方差 d_i = (a_i - n_i)^2 只在标签区非零。
最大化 Σ w_i·d_i（softmax 约束权重和为 1）会把权重全部推向标签区——收敛后
`focus_on(40,48)` 显著大于其它区。这正是细粒度判别的可学习信号来源。
"""
import math


class ContrastiveLearner:
    def __init__(self, dim=64, lr=1.0, epochs=300, seed="skudiscern-contrast"):
        self.dim = dim
        self.lr = lr
        self.epochs = epochs
        self.seed = seed
        # logits 初始为 0 -> softmax 后均匀分布
        self.logits = [0.0] * dim

    @property
    def weights(self):
        m = max(self.logits)
        exps = [math.exp(x - m) for x in self.logits]
        s = sum(exps)
        return [e / s for e in exps]

    def _saliency(self, anchor, neg):
        """逐维判别显著度：anchor 与负样本的平方差，归一化到 [0,1]。

        由于二者只在口味标签区 [40:48) 有差异，显著度只在标签区非零，其余为 0。
        """
        s = [(anchor[i] - neg[i]) ** 2 for i in range(self.dim)]
        smax = max(s) or 1.0
        return [x / smax for x in s]

    def _separation(self, saliency):
        """anchor 与负样本的加权平方差（越大越能区分）。"""
        w = self.weights
        return sum(w[i] * saliency[i] for i in range(self.dim))

    def train(self, anchor_sig, pos_sig, neg_sig):
        """确定性梯度上升，最大化 anchor 与负样本的加权显著度。返回每轮分离度。

        分离度 sep = Σ w_i·sal_i，w = softmax(logits)。softmax 目标对 logit 的
        解析梯度为 d sep / d logit_i = w_i·(sal_i - sep)。直接用它，收敛快且稳。
        """
        sal = self._saliency(anchor_sig, neg_sig)
        trace = []
        for _ in range(self.epochs):
            w = self.weights
            sep = self._separation(sal)
            trace.append(sep)
            for i in range(self.dim):
                self.logits[i] += self.lr * w[i] * (sal[i] - sep)
        return trace

    def focus_on(self, lo, hi):
        """返回注意力权重落在 [lo, hi) 区间的质量占比。"""
        return sum(self.weights[lo:hi])
