"""按查询缓存完整快照，Redis 故障时直接读 MySQL。"""
import json
import logging
from threading import Lock

import redis

import config
import mysql_pooldb as db

log = logging.getLogger(__name__)
client = redis.Redis(**config.REDIS)
COUNT = f"{config.PREFIX}:count"
LISTS = {n: f"{config.PREFIX}:list:{n}" for n in (5, 7)}
_locks = {key: Lock() for key in (COUNT, *LISTS.values())}


def _read(key):
    data = client.get(key)
    if data is None:
        return None
    try:
        value = json.loads(data)
    except ValueError:
        return None
    if key == COUNT:
        return value if type(value) is int and value >= 0 else None
    fields = {"id", "stu_name", "sex", "age"}
    if (isinstance(value, list) and len(value) <= int(key.rsplit(":", 1)[1])
            and all(isinstance(row, dict) and row.keys() == fields for row in value)):
        return value
    return None


def _cached(key, load, refresh):
    if not refresh:
        try:
            value = _read(key)
            if value is not None:
                return value
        except (redis.RedisError, UnicodeError):
            log.warning("Redis 读取异常，回源 MySQL")
            return load()
    with _locks[key]:
        if not refresh:
            try:
                value = _read(key)
                if value is not None:
                    return value
            except (redis.RedisError, UnicodeError):
                return load()
        value = load()
        try:
            client.set(key, json.dumps(value, ensure_ascii=False), ex=config.TTL)
        except redis.RedisError:
            log.warning("Redis 写入失败")
            if refresh:
                raise
        return value


def count(refresh=False):
    return _cached(COUNT, db.student_count, refresh)


def students(limit=5, refresh=False):
    return _cached(LISTS[limit], lambda: db.student_list(limit), refresh)


def invalidate():
    try:
        client.delete(COUNT, *LISTS.values())
    except redis.RedisError:
        log.warning("缓存清理失败，等待 TTL 过期")
        return False
    return True
