"""每个事务独占连接。mincached=0 允许无数据库时导入模块。"""
from contextlib import contextmanager
from contextlib import closing

import pymysql
from dbutils.pooled_db import PooledDB, TooManyConnections

from config import MYSQL, POOL_SIZE

DB_ERRORS = (pymysql.MySQLError, TooManyConnections)
pool = PooledDB(
    creator=pymysql, mincached=0, maxcached=min(8, POOL_SIZE),
    maxconnections=POOL_SIZE, blocking=False, ping=1,
    cursorclass=pymysql.cursors.DictCursor, **MYSQL,
)


@contextmanager
def transaction():
    with closing(pool.connection(shareable=False)) as conn:
        conn.begin()
        try:
            with closing(conn.cursor()) as cursor:
                yield cursor
            conn.commit()
        except BaseException:
            conn.rollback()
            raise


def one(sql, params=()):
    with transaction() as cursor:
        cursor.execute(sql, params)
        return cursor.fetchone()


def student_count():
    return one("SELECT COUNT(*) AS num FROM student WHERE is_del=0")["num"]


def student_list(limit):
    with transaction() as cursor:
        cursor.execute(
            "SELECT id, stu_name, sex, age FROM student WHERE is_del=0 ORDER BY id LIMIT %s",
            (limit,),
        )
        return list(cursor.fetchall())
