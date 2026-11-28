# 配置

见 `config.example.yaml`。关键项：

| 项 | 说明 | 默认 |
|---|---|---|
| `catalog_seed` | 目录生成种子 | `skudiscern-catalog` |
| `encoder_mode` | 编码模式 `fine/coarse/mock` | `fine` |
| `encoder_skill` | mock 模式判别能力 | `1.0` |
| `text_dim` | 文本嵌入维度 | `64` |
| `fusion_dim` | 融合维度 | `32` |
| `top_k` | 检索 Top-K | `5` |
