# 输入两个数并求和
while True:
    num1=input("请输入第一个数:")#输出的是str
    if num1 == "q":
        break
    op = input("请输入运算符 + - * /：")
    num2=input("请输入第二个数:")#输出的是str

    try:
        a = float(num1)
        b = float(num2)
    except ValueError:
        print("请输入数字")
        continue

    if op == "+":
        result=a+b
    elif op == "-":
        result=a-b
    elif op == "*":
        result=a*b
    elif op == "/":
        if b== 0:
            print("除数不能为 0")
            continue
        result = a/b

    else:
        print("运算符无效")
        continue
    print(f"结果：{result:.2f}")






