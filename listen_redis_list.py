"""保留早期脚本的入口。只需要启动一个刷新进程。"""
if __name__ == "__main__":
    import runpy
    runpy.run_module("gevent_redis_listen", run_name="__main__")
