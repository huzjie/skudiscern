# -*- coding: utf-8 -*-
"""评测指标。"""


def attribute_accuracy(preds, truths):
    """属性级准确率：预测值 == 真值的比例。"""
    if not preds:
        return 0.0
    return sum(1 for p, t in zip(preds, truths) if p == t) / len(preds)


def sku_recall_at_k(pred_lists, truth_ids, k=1):
    """精确 SKU 匹配 Recall@K：真值 sku_id 出现在前 K 候选的比例。"""
    if not pred_lists:
        return 0.0
    hit = sum(1 for pl, t in zip(pred_lists, truth_ids) if t in [x[0] for x in pl[:k]])
    return hit / len(pred_lists)


def mrr(pred_lists, truth_ids):
    """平均倒数排名（Mean Reciprocal Rank）。"""
    if not pred_lists:
        return 0.0
    total = 0.0
    for pl, t in zip(pred_lists, truth_ids):
        for rank, (sid, _) in enumerate(pl, start=1):
            if sid == t:
                total += 1.0 / rank
                break
    return total / len(pred_lists)
