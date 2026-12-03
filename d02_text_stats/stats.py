STOPWORDS = {
    "the", "and", "a", "an", "to", "of", "in", "is", "it", "that", "this",
    "i", "me", "my", "we", "you", "he", "she", "they", "was", "were", "be",
    "am", "are", "with", "for", "can", "not", "but", "so", "at", "on",
    "by", "up", "as", "if", "has", "have", "how", "when", "even", "just",
}

def load_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()

def basic_stats(text):
    words = text.split()
    return len(text), len(words), max(words, key=len)

def count_words(words, stopwords=STOPWORDS):
    freq = {}
    for w in words:
        w = w.lower().strip(".,!?;:'\"()")
        if not w or w in stopwords:
            continue
        freq[w] = freq.get(w, 0) + 1
    return freq

def top_n(freq, n=5):
    return sorted(freq.items(), key=lambda kv: -kv[1])[:n]

def main():
    text = load_text("sample.txt")
    chars, word_count, longest = basic_stats(text)
    print(f"字符数：{chars}")
    print(f"词数：{word_count}")
    print(f"最长单词：{longest}")

    freq = count_words(text.split())
    print(f"不同词数：{len(freq)}")
    print("Top5：")
    for word, count in top_n(freq):
        print(f"  {word:<12} {count}")

if __name__ == "__main__":
    main()