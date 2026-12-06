import json

class ScoreBook:
    def __init__(self, path):
        self.path = path        # 文件路径，挂在对象身上
        self.students = []      # 空列表，等 load 来填

    def load(self):
        with open(self.path, "r", encoding="utf-8") as f:
            self.students = json.load(f)     # 覆盖，不是追加
        print("载入", len(self.students), "条")

    def save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.students, f, ensure_ascii=False, indent=2)
        print("已保存", len(self.students), "条")

    def find(self, name):
        for s in self.students:
            if s["name"] == name:
                return s        # 找到就立刻结束函数
        return None             # 循环外：全部找完都没有，才返回 None

    def add(self, name, math):
        if self.find(name) is not None:
            print("已存在，跳过:", name)
            return              # 早返回，后面的代码不执行
        self.students.append({"name": name, "math": math})
        print("已添加", name)

    def show_all(self):
        for s in self.students:
            name = s.get("name", "未知")
            math = s.get("math", "缺考")     # 字段名不统一也不会崩
            print(name, math)

book = ScoreBook("students.json")
book.load()
book.add("王五", 92)
book.add("孙七", 92)      # 换成新人，才能测「真的加进去」
book.show_all()
book.save()