"""校园门户 Flask 入口。"""
import json
import secrets
from functools import wraps
from urllib.request import ProxyHandler, build_opener

from flask import (Flask, abort, redirect, render_template, request, session,
                   url_for)

import checkfunc
import config
import mysql_pooldb as db
import redis_poolcon as cache

app = Flask(__name__, static_url_path="/")
app.config.update(config.flask_config())
app.jinja_env.globals["school_name"] = "指针科技学院"


def csrf_token():
    if "csrf" not in session:
        session["csrf"] = secrets.token_urlsafe(32)
    return session["csrf"]


@app.before_request
def check_csrf():
    if request.method == "POST":
        token = request.form.get("csrf", "")
        if not token or not secrets.compare_digest(token.encode(), session.get("csrf", "").encode()):
            abort(400)


@app.after_request
def private_pages(response):
    if request.endpoint in {"about", "login", "post_user", "login_out", "http_client"}:
        response.headers["Cache-Control"] = "no-store"
    return response


def logged_in():
    if checkfunc.valid_session(session.get("user"), session.get("version")):
        return True
    if "user" in session:
        session.clear()
    return False


def login_required(view):
    @wraps(view)
    def protected(*args, **kwargs):
        if not logged_in():
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return protected


def db_error(exc):
    app.logger.error("数据库不可用 (%s)", type(exc).__name__)
    return "数据服务暂时不可用，请稍后重试", 503


for error in db.DB_ERRORS:
    app.register_error_handler(error, db_error)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/")
def home():
    return render_template("index.html", stu_num=cache.count(), client_ip=request.host)


@app.get("/about")
@login_required
def about():
    return render_template("about.html", stu_info=cache.students(), csrf=csrf_token())


@app.get("/login")
def login():
    if logged_in():
        return redirect(url_for("about"))
    return render_template("user.html", csrf=csrf_token())


@app.post("/post_user")
def post_user():
    identity = checkfunc.authenticate(request.form.get("username", "").strip(),
                                      request.form.get("pwd", ""))
    session.clear()
    if not identity:
        return render_template("user.html", error="用户名或密码错误", csrf=csrf_token()), 401
    session.permanent = True
    session["user"], session["version"] = identity
    return redirect(url_for("about"))


@app.post("/login_out")
def login_out():
    session.clear()
    return redirect(url_for("login"))


@app.get("/http_client")
@login_required
def http_client():
    try:
        with build_opener(ProxyHandler({})).open(config.HTTP_URL, timeout=3) as response:
            students = json.load(response)
    except (OSError, ValueError):
        return "学生接口暂不可用，请检查 http_server.py", 502
    return render_template("http_client.html", stu_info=students)


@app.get("/chatroom")
def chatroom():
    return render_template("chatroom.html", ws_port=config.WS_PORT)


if __name__ == "__main__":
    app.run(host=config.WEB_HOST, port=config.WEB_PORT)
