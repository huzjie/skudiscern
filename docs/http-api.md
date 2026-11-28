# HTTP API

## 端点

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/health` | 健康检查 |
| GET | `/v1/skus?category=饮料` | 目录 SKU 数 |
| POST | `/v1/query` | 查询匹配 |
| GET | `/metrics` | 运行指标 |

## 示例

```bash
curl -X POST http://127.0.0.1:8000/v1/query \
  -H "Content-Type: application/json" \
  -d '{"title":"清泉 饮料 柠檬 500ml 瓶装","category":"饮料","flavor":"柠檬","spec":"500ml","pack":"瓶装"}'
```
