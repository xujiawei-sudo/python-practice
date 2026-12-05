import json

# ---------- 第 1 段：故意造一个坏 json ----------
# 注意：少了一个右方括号 ]
f = open("broken.json", "w", encoding="utf-8")
f.write('[{"name": "张三", "math": 88}]')
f.close()
print("坏文件已生成")

# ---------- 第 2 段：尝试读它 ----------
try:
    f = open("broken.json", "r", encoding="utf-8")
    data = json.load(f)
    f.close()
    print("读到了", len(data), "条")

except json.JSONDecodeError:
    print("JSON 格式坏了，跳过这个文件")
    data = []

except FileNotFoundError:
    print("文件不存在")
    data = []

print("data =", data)