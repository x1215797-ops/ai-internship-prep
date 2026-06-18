"""
============================================================
第2周 练习题：Python操作MySQL — 学生表增删改查
============================================================

前置条件: 已在MySQL中创建了 students 数据库和 scores 表

建表SQL（在MySQL命令行里先跑）:
  CREATE DATABASE IF NOT EXISTS students;
  USE students;
  CREATE TABLE IF NOT EXISTS scores (
      id INT AUTO_INCREMENT PRIMARY KEY,
      name VARCHAR(50) NOT NULL,
      subject VARCHAR(50) NOT NULL,
      score DECIMAL(5,2) NOT NULL,
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
  );

然后: pip install pymysql
"""

import pymysql

# TODO: 改成你的MySQL连接信息
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "你的密码",
    "database": "students",
    "charset": "utf8mb4",
}


def get_connection():
    """获取数据库连接"""
    return pymysql.connect(**DB_CONFIG)


# TODO 1: 插入一条成绩
def insert_score(name, subject, score):
    """
    SQL: INSERT INTO scores (name, subject, score) VALUES (%s, %s, %s)
    用 connection.cursor() 执行
    """
    pass


# TODO 2: 查询某学生的所有成绩
def query_by_name(name):
    """
    SQL: SELECT subject, score FROM scores WHERE name = %s
    返回列表
    """
    pass


# TODO 3: 查询所有学生的平均分（用JOIN或GROUP BY）
def query_all_averages():
    """
    SQL: SELECT name, AVG(score) as avg_score FROM scores GROUP BY name
    """
    pass


# TODO 4: 删除某学生的全部成绩
def delete_by_name(name):
    """
    SQL: DELETE FROM scores WHERE name = %s
    """
    pass


# TODO 5: 主程序 — 命令行交互
def main():
    print("===== MySQL学生成绩管理 =====")
    # 实现一个简单的命令行菜单，调用上面四个函数
    pass


if __name__ == "__main__":
    main()
