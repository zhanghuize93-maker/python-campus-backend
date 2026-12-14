"""登录账号与学生资料分开，重设密码时使旧会话失效。"""
import secrets

from werkzeug.security import check_password_hash, generate_password_hash

import mysql_pooldb as db


def authenticate(username, password):
    if not (1 <= len(username) <= 64 and 1 <= len(password) <= 256):
        return None
    row = db.one(
        "SELECT username, password_hash, session_version FROM app_user WHERE username=%s",
        (username,),
    )
    if row and check_password_hash(row["password_hash"], password):
        return row["username"], row["session_version"]
    return None


def valid_session(username, version):
    if not username or not version:
        return False
    row = db.one("SELECT session_version FROM app_user WHERE username=%s", (username,))
    return bool(row and secrets.compare_digest(row["session_version"], version))


def set_password(username, password):
    if not 1 <= len(username.strip()) <= 64 or not 10 <= len(password) <= 256:
        raise ValueError("用户名应为 1–64 个字符，密码应为 10–256 个字符")
    hashed = generate_password_hash(password)
    version = secrets.token_hex(16)
    with db.transaction() as cursor:
        cursor.execute(
            "INSERT INTO app_user(username, password_hash, session_version) VALUES (%s,%s,%s) "
            "ON DUPLICATE KEY UPDATE password_hash=%s, session_version=%s",
            (username.strip(), hashed, version, hashed, version),
        )
