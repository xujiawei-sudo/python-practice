import json

# 数据：第二个人没有 math 字段
students = [
    {"name": "张三", "math": 88},
    {"name": "李四"},
    {"name": "王五", "math": 92},
]

# 写文件
f = open("student\s2.json", "w", encoding="utf-8")
json.dump(students, f, ensure_ascii=False, indent=2)
f.close()
print("写完了")

# 读回来
f = open("students2.json", "r", encoding="utf-8")
data = json.load(f)
f.close()

# 逐个检查
total = 0
for s in data:
    if "math" not in s:
        print("跳过，缺 math 字段:", s)
        continue
    print(s["name"], "的数学分:", s["math"])
    total = total + s["math"]

print("数学总分:", total)