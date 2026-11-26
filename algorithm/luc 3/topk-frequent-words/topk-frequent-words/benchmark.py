import csv
import heapq
import random
import time

import matplotlib.pyplot as plt

from top_k import count_words, top_k_heap, top_k_sort

UNIQUE_SIZES = [1_000, 10_000, 50_000, 100_000, 200_000]
K = 10
REPEATS = 3


def make_words(unique):
    random.seed(unique)
    vocab = [f"w{i}" for i in range(unique)]
    weights = [1 / (i + 1) for i in range(unique)]
    return random.choices(vocab, weights=weights, k=unique * 5)


def best_time(func, *args):
    best = float("inf")
    for _ in range(REPEATS):
        start = time.perf_counter()
        func(*args)
        best = min(best, time.perf_counter() - start)
    return best


def nlargest_select(counts, k):
    return heapq.nlargest(k, counts.items(), key=lambda item: (item[1], item[0]))


def main():
    rows = []
    for unique in UNIQUE_SIZES:
        words = make_words(unique)
        t_count = best_time(count_words, words)
        counts = count_words(words)
        t_heap = best_time(top_k_heap, counts, K)
        t_sort = best_time(top_k_sort, counts, K)
        t_nlargest = best_time(nlargest_select, counts, K)
        rows.append((len(words), len(counts), t_count, t_heap, t_sort, t_nlargest))
        print(f"words={len(words):8} unique={len(counts):7} count={t_count:.4f}s "
              f"heap={t_heap:.4f}s sort={t_sort:.4f}s nlargest={t_nlargest:.4f}s")

    with open("results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["total_words", "unique_words", "count_seconds",
                    "heap_seconds", "full_sort_seconds", "nlargest_seconds"])
        w.writerows(rows)

    plt.figure(figsize=(7, 4.5))
    uniq = [r[1] for r in rows]
    plt.plot(uniq, [r[3] for r in rows], "o-", label=f"min-heap of size {K}")
    plt.plot(uniq, [r[4] for r in rows], "o-", label="sort all words")
    plt.plot(uniq, [r[5] for r in rows], "o-", label="heapq.nlargest")
    plt.xlabel("unique words")
    plt.ylabel("selection time (s)")
    plt.title(f"Selecting the top {K} words")
    plt.legend()
    plt.tight_layout()
    plt.savefig("topk_selection_time.png", dpi=150)


if __name__ == "__main__":
    main()
