# skudiscern — 细粒度多模态商品 SKU 判别引擎

> 解决「包装近似商品」的细粒度判别：同一品牌下仅口味/香型/规格不同的近似 SKU，通用多模态模型（全局池化）几乎无法区分。本引擎用「细粒度标签区注意力 + 属性级判别 + 困难负样本对比学习」稳定区分。**零依赖纯 Python，克隆即跑，可复现可评测。**

## 一句话

把「原味 vs 清香」这种包装近似、肉眼难辨的细粒度差别，做成一条**可运行、可拆解、可复现**的判别流水线——并证明「细粒度注意力」正是判别能力的关键。

## 它解决什么问题

电商里最常见的难题：**同款商品有 8 个口味、4 个规格**，包装几乎一模一样，只有右下角一个标签不同。通用多模态模型（CLIP/ViT）的视觉侧用**全局平均池化**把整张图压成一个向量，这点差异被稀释到噪声以下，判别退化到随机猜测。

`skudiscern` 把这个问题工程化：显式建模「包装视觉签名」，把口味差异锁死在 `[40:48)` 这个 8/64 维的标签区，再用**细粒度注意力**聚焦它，稳稳定位差异。

## 核心能力

- **确定性合成商品目录**：品牌 × 口味 × 规格 × 包装 全枚举，md5 派生 RNG，逐位可复现
- **包装视觉签名**：把 SKU 五属性编码成 64 维向量，口味差异精确落在标签区
- **三模式视觉编码器**：`coarse`（全局池化，模拟通用 VLM）/ `fine`（标签区聚焦）/ `mock`（skill 可调）
- **属性级判别**：先品类 → 品牌 → 口味 → 规格 逐级最近邻，可解释
- **精确 SKU 匹配**：向量检索 + 属性一致性重排，命中唯一 sku_id
- **困难负样本挖掘 + 对比学习**：自动学出「聚焦口味标签区」的注意力
- **可复现评测**：属性准确率 / Recall@K / MRR / skill 单调曲线，可进 CI
- **零依赖 HTTP 服务** + CLI + Docker/K8s/Helm/CI

## 快速开始

```bash
git clone https://github.com/huzjie/skudiscern.git
cd skudiscern
python -m skudiscern doctor        # 零依赖自检
python -m skudiscern bench         # 评测基准
python examples/01_quickstart.py   # 第一个判别
```

## 30 秒上手

```python
from skudiscern.engine.pipeline import Pipeline

pipe = Pipeline().load_catalog(categories=["饮料"], max_sku=200)
for r in pipe.query("清泉 饮料 柠檬 500ml 瓶装", "饮料", "柠檬", "500ml", "瓶装", k=3):
    print(r["sku_id"], r["sku"].title)
```

## 目录结构

```
skudiscern/
├── catalog/        商品目录（确定性合成 + 包装视觉签名）
├── vision/         视觉编码（coarse / fine / mock）
├── text/           文本编码（属性感知）
├── multimodal/     多模态融合
├── discriminate/   属性级判别 + SKU 匹配
├── hardneg/        困难负样本 + 对比学习
├── difficulty/     难度评分 + 课程学习
├── retrieval/      向量检索 + 重排
├── eval/           评测基准
├── engine/         端到端流水线
├── api/            零依赖 HTTP 服务
├── docs/           完整文档
├── prompts/        6 套可复用提示词
├── recipes/        4 套配置配方
├── examples/       5 个示例
└── tests/          单元测试
```

## 文档

[完整文档](docs/README.md) · [细粒度原理](docs/fine-grained.md) · [架构](docs/architecture.md) · [快速上手](docs/quickstart.md)

## License

MIT
