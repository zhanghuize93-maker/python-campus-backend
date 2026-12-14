"""python manage.py init-db [--demo] 或 python manage.py set-password 用户名。"""
import argparse
from getpass import getpass
from pathlib import Path

from checkfunc import set_password
from mysql_pooldb import transaction


def init_db(demo=False):
    sql = Path(__file__).with_name("abc.sql").read_text(encoding="utf-8")
    with transaction() as cursor:
        for statement in sql.split(";"):
            if statement.strip():
                cursor.execute(statement)
        if demo:
            cursor.execute("SELECT COUNT(*) AS num FROM student")
            if cursor.fetchone()["num"] == 0:
                cursor.executemany(
                    "INSERT INTO student(stu_name, sex, age) VALUES (%s,%s,%s)",
                    [("张三", "男", 19), ("李四", "女", 20), ("王五", "男", 21),
                     ("陈晨", "女", 19), ("周宁", "女", 22), ("林峰", "男", 20)],
                )


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("init-db").add_argument("--demo", action="store_true")
    commands.add_parser("set-password").add_argument("username")
    args = parser.parse_args()
    if args.command == "init-db":
        init_db(args.demo)
    else:
        password = getpass("新密码（至少 10 个字符）: ")
        if password != getpass("再次输入: "):
            parser.error("两次输入不一致")
        try:
            set_password(args.username, password)
        except ValueError as exc:
            parser.error(str(exc))
    print("完成")


if __name__ == "__main__":
    main()
