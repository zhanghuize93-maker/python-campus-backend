"""更新示例记录，事务成功后再使相关缓存失效。"""
import mysql_pooldb as db
import redis_poolcon as cache


def update_student(student_id, name, sex):
    with db.transaction() as cursor:
        cursor.execute("UPDATE student SET stu_name=%s, sex=%s WHERE id=%s AND is_del=0",
                       (name, sex, student_id))
        changed = cursor.rowcount
    if changed:
        cache.invalidate()
    return changed


if __name__ == "__main__":
    info = input("请输入 1 号学生的新姓名和性别，用空格隔开: ").split()
    if len(info) != 2:
        raise SystemExit("需要两个字段")
    print("更新成功" if update_student(1, *info) else "没有更改")
