import json
ok = [
    {"name": "张三", "cls": "一班", "math": 88, "english": 76},
    {"name": "李四", "cls": "一班", "math": 55, "english": 90},
]
f=open("ok.json","w",encoding="utf-8")
json.dump(ok, f, ensure_ascii=False, indent=2)
f.close()
def safe_load(path):
    try:
        with open(path,"r",encoding="utf-8") as f:
            data = json.load(f)
        return data
    except json.decoder.JSONDecodeError:
        print("格式坏了",path)
        return []

    except FileNotFoundError:
        print("文件不存在",path)
        return []

print(safe_load("ok.json"))
print(safe_load("no_such.json"))     # 应该打印「文件不存在」