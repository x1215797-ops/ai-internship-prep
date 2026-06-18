"""
============================================================
第1周 练习题（二）：学生成绩管理系统（JSON持久化版）
============================================================

在 student_system.py 的基础上，增加"存到JSON文件"的功能。
关闭程序再打开，之前的数据还在。
"""

import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "student_data.json")


class Student:
    def __init__(self, name):
        self.name = name
        self.scores = {}

    def add_score(self, subject, score):
        self.scores[subject] = score
        print(f"{self.name}的{subject}成绩已添加: {score}")

    def get_average(self):
        if not self.scores:
            return 0
        return sum(self.scores.values()) / len(self.scores)

    # TODO: to_dict(self)
    # 返回 {"name": self.name, "scores": self.scores}
    def to_dict(self):
        pass


class GradeManager:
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
            print(f"{s.name}: {scores_str} | 平均: {s.get_average():.1f}")

    # TODO: save_to_file(self)
    # 1. data = [s.to_dict() for s in self.students]
    # 2. with open(DATA_FILE, "w", encoding="utf-8") as f: json.dump(data, f, ensure_ascii=False, indent=2)
    def save_to_file(self):
        pass

    # TODO: load_from_file(self)
    # 1. if not os.path.exists(DATA_FILE): return
    # 2. with open(...) as f: data = json.load(f)
    # 3. 遍历data, 创建Student对象, 加到self.students
    def load_from_file(self):
        pass


def main():
    manager = GradeManager()
    # TODO: 启动时加载数据 manager.load_from_file()

    while True:
        print("\n===== 成绩管理系统 =====")
        print("1.添加 2.成绩 3.查看 4.保存 5.退出")
        choice = input("> ").strip()
        if choice == "1":
            name = input("姓名: ").strip()
            if name: manager.add_student(name)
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
            pass  # TODO: 调用 save
        elif choice == "5":
            pass  # TODO: 退出前自动保存
            break

if __name__ == "__main__":
    main()
