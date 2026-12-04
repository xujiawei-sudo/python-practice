# 成绩分析器
# 用到：dict 累计、dict 分组、set 运算、sorted + key、列表推导式

from collections import Counter

# 原始数据：不需要数据库，先写死
STUDENTS = [
    {"name": "张三", "cls": "一班", "math": 88, "english": 76,"pyhton":78},
    {"name": "李四", "cls": "一班", "math": 55, "english": 90,"pyhton":88},
    {"name": "王五", "cls": "二班", "math": 92, "english": 61,"pyhton":68},
    {"name": "赵六", "cls": "二班", "math": 47, "english": 58,"pyhton":98},
    {"name": "钱七", "cls": "三班", "math": 73, "english": 85,"pyhton":58},
]

# 步骤 1：给每个人算总分
# 注意用 s.copy()，不要直接改原始字典 —— 原始数据要保持干净，后面还要复用
def add_total(students):
    result = []
    for s in students:
        item = s.copy()
        item["total"] = s["math"] + s["english"]+s["pyhton"]
        result.append(item)
    return result

# 步骤 2：按班级分组
# setdefault(k, []).append(x)：键不存在就先塞一个空列表，再往里面加
def group_by_class(students):
    groups = {}
    for s in students:
        groups.setdefault(s["cls"], []).append(s)
    return groups

# 步骤 3：算每个班的平均总分
# sum(... for ...) 是生成器表达式，比先建列表再 sum 省内存
def class_average(groups):
    avg = {}
    for cls, people in groups.items():
        total = sum(p["total"] for p in people)
        avg[cls] = total / len(people)
    return avg

# 步骤 4：总分前 n 名
# key=lambda s: -s["total"]：按总分降序；[:n] 在 sorted 外面
def top_n(students, n=3):
    return sorted(students, key=lambda s: -s["total"])[:n]

# 步骤 5：集合运算
# 用集合推导式 {x for x in ...}，得到的是 set，可以直接做差集
def pass_analysis(students):
    names = {s["name"] for s in students}
    both_pass = {s["name"] for s in students
                 if s["math"] >= 60 and s["english"] >= 60 and s["pyhton"] >= 60}
    at_least_one_fail = names - both_pass      # 差集：全部 - 都及格
    return both_pass, at_least_one_fail

def best_of(students, subject):
    best=students[0]
    for s in students:
        if s[subject]>best[subject]:
            best=s
    return best["name"]




if __name__ == "__main__":
    students = add_total(STUDENTS)

    print("== 每人总分 ==")
    for s in students:
        print(f"{s['name']:<6} {s['total']}")

    print("\n== 班级平均分 ==")
    groups = group_by_class(students)
    for cls, avg in class_average(groups).items():
        print(f"{cls}：{avg:.1f}")

    print("\n== 总分 Top3 ==")
    for s in top_n(students):
        print(f"{s['name']}  {s['total']}")

    print("\n== 及格情况 ==")
    both, fail = pass_analysis(students)
    print(f"两科都及格：{both}")
    print(f"至少一科不及格：{fail}")

    # Counter 用法：数一下每个班有几个人
    print("\n== 班级人数 ==")
    print(Counter(s["cls"] for s in students))

    print(best_of(students, "math"))  # 王五（92）
    print(best_of(students, "english"))  # 李四（90）