from itertools import count

s=input("第一次输入:")
print(s[::-1])

x=input("第二次输入：")
if x==x[::-1]:
    print("True")
else:
    print("False")

y=input("第三次输入：")
y1=len(y)
y2=len(y.split())
print(f"输出：字符数{y1}，词数 {y2}")

z=[1, 2, 2, 3, 4]
print(set(z))
z1=[]
for i in z:
    if i not in z1:
        z1.append(i)
print(z1)


b=[78, 92, 65, 88, 95, 70]
print(sorted(b, reverse=True)[:3])
