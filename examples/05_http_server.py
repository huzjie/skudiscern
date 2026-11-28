# -*- coding: utf-8 -*-
"""05 启动 HTTP 服务（Ctrl+C 退出）。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from skudiscern.api.server import serve

serve(port=8000)
