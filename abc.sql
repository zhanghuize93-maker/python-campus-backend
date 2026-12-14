-- 在已选中的数据库执行。已有 student 表及数据保持不变。
CREATE TABLE IF NOT EXISTS student (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    stu_name VARCHAR(255),
    sex VARCHAR(255),
    age INT,
    is_del INT DEFAULT 0,
    INDEX active_students (is_del, id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS app_user (
    username VARCHAR(64) NOT NULL PRIMARY KEY,
    password_hash VARCHAR(255) NOT NULL,
    session_version CHAR(32) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
