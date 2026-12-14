import re
import secrets
from unittest.mock import Mock

import pytest
from werkzeug.security import generate_password_hash

import app
import config
import mysql_pooldb as db


@pytest.fixture
def browser(monkeypatch):
    app.app.config.update(TESTING=True)
    monkeypatch.setattr(app.cache, "students", lambda: [])
    monkeypatch.setattr(db, "one", Mock(return_value=None))
    return app.app.test_client()


def token(response):
    return re.search(rb'name="csrf" value="([^"]+)"', response.data)[1].decode()


def login(browser, password):
    return browser.post("/post_user", data={
        "csrf": token(browser.get("/login")), "username": "demo", "pwd": password,
    })


def test_login_logout_and_reset(browser):
    password = secrets.token_urlsafe()
    row = {"username": "demo", "session_version": secrets.token_hex(16),
           "password_hash": generate_password_hash(password)}
    db.one.return_value = row
    assert login(browser, "18").status_code == 401
    result = login(browser, password)
    assert result.location == "/about"
    assert "HttpOnly" in result.headers["Set-Cookie"]
    assert "SameSite=Lax" in result.headers["Set-Cookie"]
    with browser.session_transaction() as state:
        assert state["user"] == "demo" and state.permanent
        assert "pwd" not in state and password not in str(state)
        assert row["password_hash"] not in str(state)
    page = browser.get("/about")
    assert page.status_code == 200 and page.cache_control.no_store
    assert browser.post("/login_out").status_code == 400
    assert browser.post("/login_out", data={"csrf": token(page)}).location == "/login"
    assert browser.get("/about").location == "/login"
    assert login(browser, password).status_code == 302
    row["session_version"] = secrets.token_hex(16)
    assert browser.get("/about").location == "/login"
    with browser.session_transaction() as state:
        assert "user" not in state


def test_protected_pages_and_invalid_input(browser):
    for url in ["/about", "/http_client"]:
        assert browser.get(url).location == "/login"
    assert browser.post("/post_user").status_code == 400
    assert browser.post("/post_user", data={"csrf": "非令牌"}).status_code == 400
    assert browser.post("/post_user", data={"csrf": token(browser.get("/login"))}).status_code == 401
    db.one.assert_not_called()


def test_home_and_failure(browser, monkeypatch):
    monkeypatch.setattr(app.cache, "count", lambda: 12)
    assert "人数：12 人" in browser.get("/").text
    monkeypatch.setattr(app.cache, "count", Mock(side_effect=db.TooManyConnections()))
    assert browser.get("/").status_code == 503
    assert browser.get("/health").json == {"status": "ok"}


def test_missing_secret(monkeypatch):
    monkeypatch.delenv("SECRET_KEY")
    with pytest.raises(RuntimeError):
        config.flask_config()


def test_removed_user(browser):
    with browser.session_transaction() as state:
        state.update(user="deleted", version="x")
    assert browser.get("/about").location == "/login"
