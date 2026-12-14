"""独立进程使用，补丁必须早于数据库、网络和锁的导入。"""
if __name__ == "__main__":
    from gevent import monkey
    monkey.patch_all()

import logging

import gevent
from redis import RedisError

import config
import mysql_pooldb as db
import redis_poolcon as cache


def refresh_lists():
    for limit in cache.LISTS:
        cache.students(limit, refresh=True)


def refresh_count():
    cache.count(refresh=True)


def repeat(task):
    while True:
        try:
            task()
        except (*db.DB_ERRORS, RedisError) as exc:
            logging.warning("%s 刷新失败 (%s)，稍后重试", task.__name__, type(exc).__name__)
        gevent.sleep(config.REFRESH_INTERVAL)


def main(once=False):
    jobs = (refresh_count, refresh_lists)
    workers = [gevent.spawn(job) if once else gevent.spawn(repeat, job) for job in jobs]
    try:
        gevent.joinall(workers, raise_error=True)
    finally:
        gevent.killall(workers)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--once", action="store_true", help="只刷新一次，用于检查配置")
    main(parser.parse_args().once)
