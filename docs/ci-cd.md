# CI/CD

`.github/workflows/ci.yml` 在 Python 3.9 / 3.11 / 3.13 上运行：

1. `python -m skudiscern doctor`
2. `python -m unittest discover -s tests -v`
3. 基准脚本

全部零依赖，无需安装任何第三方包。
