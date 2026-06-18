"""
============================================================
第1周 练习题（一）：学生成绩管理系统（面向对象）
============================================================

用类实现一个学生成绩管理系统，支持添加学生、录入成绩、计算平均分。

运行: python student_system.py
"""

# ============================================================
# Step 1: Student 类
# ============================================================

class Student:
    """学生类: 有姓名和多门课的成绩"""

    # TODO: 写 __init__(self, name)
    # 存 self.name = name, self.scores = {} (空字典)
    def __init__(self, name):
        # 你的代码
        pass

    # TODO: add_score(self, subject, score)
    # 把成绩存到 self.scores[subject] = score，打印 "{name}的{subject}成绩已添加: {score}"
    def add_score(self, subject, score):
        pass

    # TODO: get_average(self)
    # 返回平均分。如果self.scores为空，返回0
    def get_average(self):
        pass


# ============================================================
# Step 2: GradeManager 类
# ============================================================

class GradeManager:
    """管理所有学生"""

    def __init__(self):
        # TODO: self.students = []
        pass

    # TODO: add_student(self, name)
    # 创建Student，加到self.students，打印提示
    def add_student(self, name):
        pass

    # TODO: find_student(self, name)
    # 遍历self.students返回名字匹配的Student，找不到返回None
    def find_student(self, name):
        pass

    # TODO: show_all(self)
    # 遍历打印每个学生的名字、各科成绩、平均分
    def show_all(self):
        pass


# ============================================================
# Step 3: 命令行菜单
# ============================================================

def main():
    manager = GradeManager()
    while True:
        print("\n===== 学生成绩管理系统 =====")
        print("1. 添加学生")
        print("2. 添加成绩")
        print("3. 查看所有")
        print("4. 退出")
        choice = input("选择 (1-4): ").strip()

        # TODO: 根据choice调用不同功能
        # 1 -> input姓名, manager.add_student
        # 2 -> input姓名+科目+分数, manager.find_student然后student.add_score
        # 3 -> manager.show_all
        # 4 -> break

if __name__ == "__main__":
    main()
