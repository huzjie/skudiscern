# 故障排查

| 症状 | 原因 | 解决 |
|---|---|---|
| `ModuleNotFoundError: skudiscern` | 未在项目根目录运行 | `cd` 到项目根目录 |
| `fine <= coarse` | 抽样噪声（n 太小） | 增大 `n` 或固定 seed |
| 曲线不单调 | mock 采样波动 | 用容差判定，增大样本数 |
