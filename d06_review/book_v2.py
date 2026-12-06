import json

class ScoreBook:
    def __init__(self, path):
        self.path = path        # 文件路径，挂在对象身上
        self.students = []      # 空列表，等 load 来填

    def _read(self):
        # 私有方法：只负责「安全读取」，不打印条数
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                return json.load(f)          # 成功：直接返回列表
        except FileNotFoundError:
            print("文件不存在，从空数据开始")
            return []                        # 兜底：空列表，程序继续
        except json.JSONDecodeError:
            print("json 格式坏了，从空数据开始")
            return []

    def load(self):
        self.students = self._read()         # 复用 _read，别重复写 try
        print("载入", len(self.students), "条")

    def save(self):
        try:
            with open(self.path, "w", encoding="utf-8") as f:
                json.dump(self.students, f, ensure_ascii=False, indent=2)
        except PermissionError:
            print("文件被占用，保存失败")
            return                           # 失败就直接结束，别打印「已保存」
        print("已保存", len(self.students), "条")

    def find(self, name):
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
            print(s.get("name", "未知"), s.get("math", "缺考"))

    def average(self):
        total = 0
        count = 0
        for s in self.students:
            math = s.get("math")
            if math is None:
                continue
            total = total + math
            count = count + 1
        if count == 0:
            return 0
        return total // count

book = ScoreBook("students.json")
book.load()
print("平均分:", book.average())
book.add("孙七", 92)
book.show_all()
book.save()