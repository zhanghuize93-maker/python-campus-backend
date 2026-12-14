# 本机性能验证

2026-12-14 在 Windows 本机测试。Python 3.10.11、Flask 3.1.3、Waitress 3.0.2、MySQL 5.7.44、Redis 5.0.14.1、Nginx 1.29.5。单个 Waitress 实例使用 8 线程，数据库池上限 16，示例库有 6 条学生记录。

每组先预热 1 次，再用 12 个客户端线程发出 300 次请求，每次新建 HTTP 连接。只统计 HTTP 200 且响应体非空的成功请求。耗时含建连和读取响应，单位为毫秒。

| 入口 | 成功 / 总数 | 成功请求每秒 | P50 | P95 | P99 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Waitress 首页 | 300 / 300 | 1145.0 | 8.74 | 23.28 | 27.61 |
| Nginx 转发首页 | 300 / 300 | 1003.5 | 9.38 | 28.08 | 31.35 |
| Waitress /health | 300 / 300 | 1618.1 | 5.46 | 21.00 | 25.04 |

## 复现

启动数据库、Redis、Waitress 与 Nginx 后，在项目虚拟环境运行。

```powershell
python gevent_redis_listen.py --once
python benchmark.py --port 8080 -n 300 -c 12
python benchmark.py --port 8000 -n 300 -c 12
python benchmark.py --path /health -n 300 -c 12
```

首页主要覆盖 Redis 命中和模板渲染。健康端点不访问外部服务。压测客户端与服务端共享一台机器，单轮样本量小，结果无法代表公网、冷缓存、登录或持续高负载下的容量。

## 补充检查

- 通过 PyCharm 启动 Waitress，经 Nginx 再发 50 次首页请求，全部成功。
- 使用 12 个线程绕过缓存，直接使用连接池读取 240 次学生人数，全部返回 6。
- 将测试进程指向未监听的 Redis 端口，首页回源 MySQL，返回 HTTP 200 和人数 6。
- 在独立示例库测试事务回滚、缓存过期回填、登录、改密失效、登出、HTTP 列表与 WebSocket 查询。
