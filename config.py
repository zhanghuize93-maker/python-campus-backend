"""环境变量优先于项目根目录的 .env。"""
import os
from datetime import timedelta
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"), interpolate=False)


def number(name, default, minimum=1, maximum=65535):
    value = int(os.getenv(name, default))
    if not minimum <= value <= maximum:
        raise ValueError(f"{name} 超出范围 {minimum}..{maximum}")
    return value


def flask_config():
    secret = os.getenv("SECRET_KEY", "")
    if len(secret) < 32:
        raise RuntimeError("请在 .env 中配置至少 32 字符的随机 SECRET_KEY")
    return dict(
        SECRET_KEY=secret,
        SESSION_COOKIE_NAME="campus_session",
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SECURE=os.getenv("COOKIE_SECURE", "false").lower() in ("1", "true", "yes"),
        SESSION_COOKIE_SAMESITE="Lax",
        PERMANENT_SESSION_LIFETIME=timedelta(minutes=number("SESSION_MINUTES", 30)),
        MAX_CONTENT_LENGTH=16 * 1024,
    )


MYSQL = dict(
    host=os.getenv("MYSQL_HOST", "127.0.0.1"),
    port=number("MYSQL_PORT", 3306),
    user=os.getenv("MYSQL_USER", "campus"),
    password=os.getenv("MYSQL_PASSWORD", ""),
    database=os.getenv("MYSQL_DATABASE", "abc"),
    charset="utf8mb4",
    connect_timeout=3, read_timeout=5, write_timeout=5,
)
POOL_SIZE = number("MYSQL_POOL_SIZE", 16)
REDIS = dict(
    host=os.getenv("REDIS_HOST", "127.0.0.1"),
    port=number("REDIS_PORT", 6379),
    db=number("REDIS_DB", 0, minimum=0),
    password=os.getenv("REDIS_PASSWORD") or None,
    socket_connect_timeout=0.3, socket_timeout=0.5,
    decode_responses=True, max_connections=32,
)
PREFIX = f"{os.getenv('CACHE_PREFIX', 'campus')}:{MYSQL['database']}:v1"
TTL = number("CACHE_TTL", 60, maximum=86400)
REFRESH_INTERVAL = number("REFRESH_INTERVAL", 10)
WEB_HOST = os.getenv("WEB_HOST", "127.0.0.1")
WEB_PORT = number("WEB_PORT", 8000)
WEB_THREADS = number("WEB_THREADS", 8, maximum=512)
HTTP_PORT = number("HTTP_PORT", 8001)
HTTP_URL = f"http://127.0.0.1:{HTTP_PORT}/"
WS_PORT = number("WS_PORT", 8888)
