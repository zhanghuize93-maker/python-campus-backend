"""仅供本机 HTTP 通信练习，禁止公开代理此端口。"""
from flask import Flask, jsonify
from waitress import serve

import config
import mysql_pooldb as db
import redis_poolcon as cache

app = Flask(__name__)


@app.get("/")
def home():
    try:
        return jsonify(cache.students(7))
    except db.DB_ERRORS:
        return {"error": "database unavailable"}, 503


if __name__ == "__main__":
    serve(app, host="127.0.0.1", port=config.HTTP_PORT)
