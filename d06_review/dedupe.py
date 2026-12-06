import json

# ---------- 1. 读文件 ----------
with open("students.json", "r", encoding="utf-8") as f:
    data = json.load(f)
print("去重前:", len(data))        # 打印条数，不是整个列表

# ---------- 2. 两个空列表 ----------
clean = []      # 要保留的学生
names = []      # 已经见过的名字

# ---------- 3. 逐个检查 ----------
for s in data:
    if s["name"] in names:              # 名字在名单里 → 重复
        print("丢弃重复:", s["name"])     # 打印具体是谁，不是「名字」两个字
        continue                        # 跳过本轮剩下的代码
    names.append(s["name"])             # 没见过 → 名字登记进名单
    clean.append(s)                     # 同时把这个人留下

# ---------- 4. 写回 ----------
with open("students.json", "w", encoding="utf-8") as f:
    json.dump(clean, f, ensure_ascii=False, indent=2)   # 中文原样 + 缩进

print("去重后:", len(clean))