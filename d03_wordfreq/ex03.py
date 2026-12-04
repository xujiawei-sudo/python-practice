from collections import Counter
words = "a b a c b a".split()
frq={}
# 1. 用手写 dict 统计
for word in words:
        frq[word]=frq.get(word,0)+1

# 2. 用 Counter 统计
word=Counter(words)
# 3. 打印两个结果
print(frq)
print(word)
# 4. assert 两者相等
assert frq ==word

#1.合并两个字典，相同键的值相加
d1 = {"a": 1, "b": 2}
d2 = {"b": 3, "c": 4}
# 期望 {"a": 1, "b": 5, "c": 4}
result=d1.copy()
for k, v in d2.items():
    result[k]=result.get(k,0)+v
print(result)

result1={}
for d in(d1,d2):
    for k,v in d.items():
        result1[k]=result1.get(k,0)+v
print(result1)

s="Hello world".lower()
st={}
for c in s:
    if c ==" ":
        continue
    st[c]=st.get(c,0)+1
print(st)

wordss = ["apple", "ant", "banana", "bear", "cat"]
st1={}
for w in wordss:
    k=w[0].lower()
    st1.setdefault(k,[]).append(w)
print(st1)

sales = [("苹果", 3), ("香蕉", 5), ("苹果", 2), ("橙子", 1)]
total={}
for name,qty in sales:
    total[name]=total.get(name,0)+qty
print(total)



