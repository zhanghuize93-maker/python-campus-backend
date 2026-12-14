"""Waitress 使用原生线程，Gevent 刷新任务在独立进程运行。"""
from waitress import serve

import config
from wsgi import app

if __name__ == "__main__":
    serve(app, host=config.WEB_HOST, port=config.WEB_PORT,
          threads=config.WEB_THREADS, channel_timeout=30,
          max_request_body_size=16384)
