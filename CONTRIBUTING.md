# 贡献指南

欢迎贡献。请遵循以下约定：

1. 所有代码零依赖（仅标准库），保持「克隆即跑」。
2. 新模块必须确定性可复现（使用 `skudiscern.utils.rng` 派生 RNG）。
3. 评测指标必须随 skill 单调，可进 CI。
4. 提交前运行 `make doctor test`。

## 目录约定
- `skudiscern/` 核心包
- `tests/` 单元测试
- `examples/` 示例脚本
- `benchmarks/` 基准
- `docs/` 文档
- `prompts/` 提示词模板
- `recipes/` 配置配方
