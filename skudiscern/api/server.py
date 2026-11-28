# -*- coding: utf-8 -*-
"""零依赖 HTTP 服务（基于 stdlib http.server）。

暴露端点：
  GET  /health                   健康检查
  GET  /v1/skus?category=饮料    列出目录 SKU 数
  POST /v1/query                 查询匹配（body: title/category/flavor/spec/pack）
  POST /v1/classify              属性判别（body: signature 或 title 等）
  GET  /metrics                  运行指标
"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

from ..engine.pipeline import Pipeline


class _Handler(BaseHTTPRequestHandler):
    pipeline = None

    def _send(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False, default=str).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/health":
            return self._send(200, {"status": "ok"})
        if u.path == "/v1/skus":
            q = parse_qs(u.query)
            cat = q.get("category", [None])[0]
            skus = self.pipeline.skus
            if cat:
                skus = [s for s in skus if s.category == cat]
            return self._send(200, {"count": len(skus)})
        if u.path == "/metrics":
            return self._send(200, {"catalog_size": len(self.pipeline.skus)})
        self._send(404, {"error": "not found"})

    def do_POST(self):
        u = urlparse(self.path)
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length) if length else b"{}"
        try:
            data = json.loads(raw.decode("utf-8"))
        except Exception:
            return self._send(400, {"error": "invalid json"})
        if u.path == "/v1/query":
            res = self.pipeline.query(
                title=data.get("title", ""),
                category=data.get("category", "饮料"),
                flavor=data.get("flavor", "原味"),
                spec=data.get("spec", "500ml"),
                pack=data.get("pack", "瓶装"),
                k=int(data.get("k", 5)),
            )
            return self._send(200, {
                "results": [
                    {"sku_id": r["sku_id"], "score": r["score"],
                     "title": r["sku"].title if r["sku"] else None}
                    for r in res
                ]
            })
        self._send(404, {"error": "not found"})

    def log_message(self, *args):
        pass


def serve(config=None, host="127.0.0.1", port=8000):
    cfg = config or {}
    server_cfg = cfg.get("server", {})
    host = server_cfg.get("host", host)
    port = server_cfg.get("port", port)
    pipe = Pipeline(cfg).load_catalog()
    _Handler.pipeline = pipe
    httpd = ThreadingHTTPServer((host, port), _Handler)
    print(f"skudiscern serving on http://{host}:{port}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
