import asyncio
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import Mock, call

import gevent
import pytest
import redis

import config
import gevent_redis_listen as worker
import mysql_pooldb as db
import redis_poolcon as cache
import websocket_server as ws
from 修改张三的值并同步缓存 import update_student


@pytest.fixture
def store(monkeypatch):
    client = Mock()
    client.get.return_value = None
    monkeypatch.setattr(cache, "client", client)
    return client


def test_commit_and_return(monkeypatch):
    conn = Mock()
    monkeypatch.setattr(db.pool, "connection", Mock(return_value=conn))
    with db.transaction() as cursor:
        assert cursor is conn.cursor.return_value
    assert conn.mock_calls == [call.begin(), call.cursor(), call.cursor().close(),
                               call.commit(), call.close()]


@pytest.mark.parametrize("fail_commit", [True, False])
def test_rollback_on_failure(monkeypatch, store, fail_commit):
    conn = Mock()
    monkeypatch.setattr(db.pool, "connection", Mock(return_value=conn))
    action = conn.commit if fail_commit else conn.cursor.return_value.execute
    action.side_effect = RuntimeError
    with pytest.raises(RuntimeError):
        update_student(1, "张三", "男")
    assert conn.commit.call_count == int(fail_commit)
    conn.rollback.assert_called_once()
    conn.close.assert_called_once()
    store.delete.assert_not_called()


def test_invalidation_after_commit(monkeypatch, store):
    conn = Mock()
    monkeypatch.setattr(db.pool, "connection", Mock(return_value=conn))
    store.delete.side_effect = lambda *keys: conn.commit.assert_called_once()
    update_student(1, "李四", "女")
    store.delete.assert_called_once_with(cache.COUNT, *cache.LISTS.values())


@pytest.mark.parametrize("payload", [None, "{", "-1", "false", '"42"'])
def test_invalid_or_missing(store, monkeypatch, payload):
    store.get.return_value = payload
    monkeypatch.setattr(db, "student_count", lambda: 4)
    assert cache.count() == 4
    store.set.assert_called_once_with(cache.COUNT, "4", ex=config.TTL)


def test_empty_list_hit_and_refresh(store, monkeypatch):
    store.get.return_value = "[]"
    monkeypatch.setattr(db, "student_list", Mock(return_value=[]))
    assert cache.students() == []
    db.student_list.assert_not_called()
    cache.students(7, refresh=True)
    store.set.assert_called_once_with(cache.LISTS[7], "[]", ex=config.TTL)
    assert cache.LISTS[5] != cache.LISTS[7]


def test_redis_down(store, monkeypatch):
    monkeypatch.setattr(db, "student_count", lambda: 42)
    store.get.side_effect = redis.ConnectionError()
    assert cache.count() == 42
    store.get.side_effect = None
    store.set.side_effect = redis.TimeoutError()
    assert cache.count() == 42
    with pytest.raises(redis.TimeoutError):
        cache.count(refresh=True)


def test_simultaneous_miss(store, monkeypatch):
    data = {}
    store.get.side_effect = data.get
    store.set.side_effect = lambda key, value, ex: data.update({key: value})
    monkeypatch.setattr(db, "student_count", Mock(return_value=0))
    with ThreadPoolExecutor(8) as threads:
        assert list(threads.map(lambda _: cache.count(), range(40))) == [0] * 40
    db.student_count.assert_called_once()


def test_concurrent_workers(monkeypatch):
    events = []

    def task(name):
        events.append(name)
        gevent.sleep(0)
        events.append("done")

    monkeypatch.setattr(worker, "refresh_count", lambda: task("count"))
    monkeypatch.setattr(worker, "refresh_lists", lambda: task("lists"))
    worker.main(once=True)
    assert events == ["count", "lists", "done", "done"]


def test_websocket_name_is_parameter(monkeypatch):
    monkeypatch.setattr(db, "one", Mock(return_value=None))
    assert asyncio.run(ws.reply("O'Neil在吗？")) == "你所找的人不存在"
    sql, params = db.one.call_args.args
    assert "O'Neil" not in sql and params == ("O'Neil",)
