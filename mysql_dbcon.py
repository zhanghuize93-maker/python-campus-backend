"""独立连接演示，Web 请求请用 mysql_pooldb.transaction。"""
import pymysql
from config import MYSQL

if __name__ == "__main__":
    with pymysql.connect(**MYSQL) as conn, conn.cursor() as cursor:
        cursor.execute("SELECT VERSION()")
        print(cursor.fetchone()[0])
