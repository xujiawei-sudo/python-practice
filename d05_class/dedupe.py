import json

with open("students.json", "r", encoding="utf-8") as f:
    data = json.load(f)
print("去重前:", len(data))

clean = []
names = []
for s in data:
    if s["name"] in names:
        print("丢弃重复:", s["name"])
        continue
    names.append(s["name"])
    clean.append(s)

print("去重后:", len(clean))

with open("students.json", "w", encoding="utf-8") as f:
    json.dump(clean, f, ensure_ascii=False, indent=2)
print("已写回")