import heapq
import re
import sys
import time


class _Entry:
    __slots__ = ("count", "word")

    def __init__(self, count, word):
        self.count = count
        self.word = word

    def __lt__(self, other):
        if self.count != other.count:
            return self.count < other.count
        return self.word > other.word


def tokenize(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def count_words(words):
    counts = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    return counts


def top_k_heap(counts, k):
    if k <= 0:
        return []
    heap = []
    for word, count in counts.items():
        entry = _Entry(count, word)
        if len(heap) < k:
            heapq.heappush(heap, entry)
        elif heap[0] < entry:
            heapq.heapreplace(heap, entry)
    result = sorted(heap, key=lambda e: (-e.count, e.word))
    return [(e.word, e.count) for e in result]


def top_k_sort(counts, k):
    if k <= 0:
        return []
    ordered = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return ordered[:k]


def main():
    if len(sys.argv) != 3:
        print("usage: python top_k.py <text_file> <k>")
        sys.exit(1)
    path, k = sys.argv[1], int(sys.argv[2])
    with open(path, encoding="utf-8") as f:
        text = f.read()

    start = time.perf_counter()
    counts = count_words(tokenize(text))
    t_count = time.perf_counter() - start

    start = time.perf_counter()
    result = top_k_heap(counts, k)
    t_heap = time.perf_counter() - start

    for word, count in result:
        print(f"{word}\t{count}")
    print(f"\nunique words: {len(counts)}")
    print(f"counting time: {t_count:.5f}s")
    print(f"heap selection time: {t_heap:.5f}s")


if __name__ == "__main__":
    main()
