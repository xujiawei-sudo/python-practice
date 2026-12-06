import json

class ScoreBook:
    def __init__(self, path):
        self.path = path
        self.students = []

    def load(self):
        with open(self.path, "r", encoding="utf-8") as f:
            self.students = json.load(f)
        print("载入", len(self.students), "条")

    def save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.students, f, ensure_ascii=False, indent=2)
        print("已保存", len(self.students), "条")

    def find(self, name):
        # 找到就返回那个学生字典，找不到返回 None
        for s in self.students:
            if s["name"] == name:
                return s
        return None

    def add(self, name, math):
        if self.find(name) is not None:
            print("已存在，跳过:", name)
            return
        self.students.append({"name": name, "math": math})
        print("已添加", name)

    def show_all(self):
        for s in self.students:
            print(s["name"], s["math"])

book = ScoreBook("students.json")
book.load()
book.add("王五", 92)      # 第一次出现：加进去
book.add("王五", 99)      # 第二次出现：应该跳过
book.add("赵六", 60)      # 新人：加进去
book.show_all()
book.save()