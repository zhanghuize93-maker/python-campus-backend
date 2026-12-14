# Python 高并发后端实践 · 校园门户

用一个学生信息门户演示 Flask 请求处理、MySQL 事务、Redis 缓存和 Gevent 定时刷新。首页展示有效学生人数，登录后查看按学号排序的学生列表。项目还包含 HTTP 和 WebSocket 通信示例。

**Python 3.10+** · Flask · Waitress · PyMySQL / DBUtils · Redis · Gevent · Nginx

[快速启动](#快速启动) · [架构](#架构) · [本机性能记录](docs/performance.md) · [自动化测试](.github/workflows/tests.yml)

## 快速启动

以下命令适用于 Windows PowerShell。先准备一个独立的 MySQL 数据库和可连接的数据库账号。推荐运行 Redis，也可以先验证无缓存模式。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
if (!(Test-Path .env)) { Copy-Item .env.example .env }
.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))"
```

把最后一条命令生成的随机串填入本机 `.env` 的 `SECRET_KEY`，再填写 MySQL 和 Redis 参数。环境变量优先级高于文件。所有 Web 实例应共用密钥，换密钥会让已有会话失效。HTTPS 部署设 `COOKIE_SECURE=true`。请勿上传 `.env`、运行目录或数据库备份。

```powershell
.\.venv\Scripts\python.exe manage.py init-db --demo
.\.venv\Scripts\python.exe manage.py set-password demo
.\.venv\Scripts\python.exe waitress_start.py
```

打开 [首页](http://127.0.0.1:8000/) 或 [登录页](http://127.0.0.1:8000/login)。在 PyCharm 中选择项目的 `.venv\Scripts\python.exe`，运行 `waitress_start.py`。调试时可改用 `app.py`，二者默认都监听 8000，一次只运行一个。

### 从原课程项目迁移

- 备份数据库，检查 [abc.sql](abc.sql) 的字段与现有表一致，再运行 `manage.py init-db`。该命令只创建缺少的表，不删除现有学生数据。只有加上 `--demo` 且学生表为空时才写入六条示例记录。
- 初始化需要建表权限，日常 Web 查询只需读权限。设置账号需要对 `app_user` 的读写权限，修改学生资料需要 `student` 的更新权限。
- 学生可以重名，登录账号单独管理。用 `set-password 用户名` 创建或重设账号，交互式输入 10–256 个字符。年龄不再参与认证。密码仅保存 Werkzeug 哈希，Session 只含用户名、随机版本和表单令牌等状态。改密后旧会话在下一次访问受保护页面时失效。
- 提交登录和退出表单时须包含页面生成的 CSRF 令牌。默认会话有效期 30 分钟，活跃时续期。

## 架构

```mermaid
flowchart LR
    U[浏览器] --> N[Nginx 8080]
    N --> W[Waitress + Flask 8000]
    W -->|人数和列表| R[(Redis)]
    W -->|认证或缓存未命中| P[DBUtils 连接池]
    P --> M[(MySQL)]
    G[Gevent 独立进程] -->|读取| M
    G -->|定时刷新| R
    W --> H[HTTP 示例 8001]
    U --> S[本机 WebSocket 8888]
```

| 模块 | 行为 |
| --- | --- |
| [config.py](config.py) | 统一读取 [.env.example](.env.example) 中列出的配置，启动 Web 前检查密钥 |
| [mysql_pooldb.py](mysql_pooldb.py) | 事务独占连接和游标，成功提交、异常回滚、最终归还。池耗尽时快速返回 503 |
| [redis_poolcon.py](redis_poolcon.py) | 人数、5 条和 7 条列表分键缓存。整份 JSON 一次写入，默认 TTL 60 秒，允许空列表和零人数 |
| [gevent_redis_listen.py](gevent_redis_listen.py) | 两个协程每 10 秒刷新，依赖暂时失败时重试。补丁限于独立进程 |
| [app.py](app.py) | 首页、登录、退出、学生列表和通信演示。GET /health 仅表明 Web 进程可响应 |

同一进程内的并发缓存未命中按键加锁。Redis 连接失败时 Web 请求直接查询 MySQL。学生修改提交后清除缓存，跨进程并发写入期间仍可能短暂读到旧值，后续刷新或 TTL 到期后重新读取。默认每个进程最多 16 个数据库连接，部署多个实例时需按总连接数规划。

## 可选服务

在激活虚拟环境后，按需要在独立终端运行。

| 命令 | 用途 |
| --- | --- |
| `python gevent_redis_listen.py --once` | 验证数据库与 Redis 并预热缓存，去掉参数后常驻 |
| `python http_server.py` | 提供本机 8001 演示接口，登录后访问 /http_client |
| `python websocket_server.py` | 为 /chatroom 提供本机 8888 服务，试发“张三在吗？” |
| `python -m pytest -q` | 单元测试，与外部数据库和缓存隔离 |
| `python benchmark.py -n 300 -c 12` | 本机首页并发冒烟测试，输出错误数、吞吐量和分位耗时 |

HTTP 与 WebSocket 示例仅用于本机教学，未设置独立鉴权，请勿对公网转发。缓存刷新器只需一个进程。历史入口 `listen_redis_list.py` 与 Gevent 入口等效。

### Nginx 与进程管理

把 [deploy/nginx.conf](deploy/nginx.conf) 复制到独立 Nginx 安装目录的 `conf/campus.conf`。在 Nginx 根目录运行以下命令。

```powershell
.\nginx.exe -t -c conf/campus.conf
.\nginx.exe -c conf/campus.conf
# 停止
.\nginx.exe -c conf/campus.conf -s quit
```

浏览器访问 [本机代理](http://127.0.0.1:8080/)。如调整 `WEB_PORT`，同步修改 upstream。扩展时在另一个终端设置 `$env:WEB_PORT=8002`，再启动第二个 Waitress，启用 upstream 中对应的备用配置行，重新检查并加载配置。

可选用 [Supervisor 配置](supervisor/supervisord.conf) 管理 Web 和刷新器。在已激活的虚拟环境中安装适配平台的 Supervisor，再运行 `supervisord -c supervisor/supervisord.conf`。手动启动的同端口服务须先退出。

## 目录与排错

- `templates/` 和 `static/` 存放门户页面和资源，`examples/` 保留课程练习，部分练习另需 requests 或 pybloom-live 和本地素材。
- `tests/` 存放自动化测试，GitHub Actions 配置覆盖 Python 3.10 和 3.12。实测方法与范围见 [性能记录](docs/performance.md)。
- 首页出现 503 时，检查数据库地址、账号权限和表结构。可单独运行 `python mysql_dbcon.py` 和 `python redis_dbcon.py` 验证连接。
- /http_client 返回 502 时，检查 `http_server.py` 和 `HTTP_PORT`。登录后仍跳回登录页时，检查实例密钥、Cookie 的 HTTPS 设置和账号状态。
- 虚拟环境、IDE 状态、本机安装包、日志及凭据均已从 Git 排除。
