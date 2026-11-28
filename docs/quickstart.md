# 快速上手

## 30 秒跑通

```bash
# 1. 克隆
git clone https://github.com/huzjie/skudiscern.git
cd skudiscern

# 2. 自检（零依赖，无需 pip install）
python -m skudiscern doctor
```

期望输出全部 `[OK]`。

## 第一个判别

```python
from skudiscern.catalog.generator import CatalogGenerator
from skudiscern.eval.benchmark import Benchmark
from skudiscern.vision.encoder import VisualEncoder

gen = CatalogGenerator()
skus = gen.generate(categories=["饮料"], brands=["清泉"], flavors=["原味", "柠檬"], specs=["500ml"], packs=["瓶装"])

bench = Benchmark()
fine = VisualEncoder(mode="fine")
print("口味判别准确率:", bench.attribute_benchmark(skus, fine, attribute="口味", n=40))
```

## 启动 HTTP 服务

```bash
python examples/05_http_server.py
# 另开终端
curl http://127.0.0.1:8000/health
```
