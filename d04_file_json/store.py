import json

students = [
    {"name": "张三", "cls": "一班", "math": 88, "english": 76},
    {"name": "李四", "cls": "一班", "math": 55, "english": 90},
]
f=open("students.json","w",encoding="utf-8")
json.dump(students, f, ensure_ascii=False, indent=2)
f.close()

print("写完了")

f=open("students.json","r",encoding="utf-8")
data = json.load(f)
f.close()

print("读回来几条:", len(data))
print("第一个人:", data[0]["name"])

