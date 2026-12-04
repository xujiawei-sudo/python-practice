from collections import Counter
STOPWORDS = {"the", "and", "a", "to", "of", "in", "is", "it", "that", "this", "i", "my", "me"}
with open("sample.txt", "r", encoding="utf-8") as f:
    text = f.read()
words = text.split()
print(words[:10])
print(f"总词数：{len(words)}")
cleaned=[]
for word in words:
    w=word.lower().strip(".,!?;:'\"()")
    if not w or w in STOPWORDS:
        continue
    cleaned.append(w)
print(f"清洗后：{len(cleaned)}")
print(cleaned[:10])
frq={}
for word in cleaned:
    frq[word]=frq.get(word,0)+1
top5 = sorted(frq.items(), key=lambda kv: -kv[1])[:5]
print(top5)
print(f"不同词数：{len(frq)}")
counter = Counter(cleaned)
assert dict(frq) == dict(counter), "两种统计不一致"
print(counter.most_common(5))