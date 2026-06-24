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

    def __init__(self, name):
        self.name = name
        self.scores = {}

    def add_score(self, subject, score):
        self.scores[subject] = score
        print(f"{self.name}的{subject}成绩已添加: {score}")


# ============================================================
# Step 2: GradeManager 类
# ============================================================

class GradeManager:
    """管理所有学生"""

    def __init__(self):
        self.students = []

    def add_student(self, name):
        self.students.append(Student(name))
        print(f"{name}已添加")

    def find_student(self, name):
        for s in self.students:
            if s.name == name:
                return s
        print(f"未找到: {name}")
        return None

    def show_all(self):
        if not self.students:
            print("暂无学生")
            return
        print("=== 成绩总览 ===")
        for s in self.students:
            scores_str = ", ".join(f"{k}={v}" for k, v in s.scores.items())
            print(f"{s.name}: {scores_str}")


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

        if choice == "1":
            name = input("姓名: ").strip()
            if name:
                manager.add_student(name)
        elif choice == "2":
            name = input("姓名: ").strip()
            s = manager.find_student(name)
            if s:
                subj = input("科目: ").strip()
                try:
                    score = float(input("分数: "))
                    s.add_score(subj, score)
                except ValueError:
                    print("分数必须是数字")
        elif choice == "3":
            manager.show_all()
        elif choice == "4":
            break
        else:
            print("无效输入，请选择1-4")

if __name__ == "__main__":
    main()
