import json

def load_students(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data

students = load_students("students.json")
print("读回来:", len(students))
print(students[0]["name"])