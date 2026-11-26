import random
import time
import csv

import matplotlib.pyplot as plt

from sorts import insertion_sort, merge_sort, quick_sort, python_sorted

SIZES = [1_000, 5_000, 10_000, 50_000, 100_000]
INSERTION_LIMIT = 10_000
REPEATS = 3

ALGORITHMS = {
    "insertion": insertion_sort,
    "merge": merge_sort,
    "quick": quick_sort,
    "sorted()": python_sorted,
}


def make_data(kind, n):
    data = list(range(n))
    if kind == "reversed":
        data.reverse()
    elif kind == "random":
        random.seed(n)
        random.shuffle(data)
    return data


def measure(func, data):
    best = float("inf")
    for _ in range(REPEATS):
        start = time.perf_counter()
        func(data)
        best = min(best, time.perf_counter() - start)
    return best


def main():
    results = []
    for kind in ["sorted", "reversed", "random"]:
        for n in SIZES:
            data = make_data(kind, n)
            for name, func in ALGORITHMS.items():
                if name == "insertion" and n > INSERTION_LIMIT:
                    continue
                t = measure(func, data)
                results.append((kind, n, name, t))
                print(f"{kind:9} n={n:7} {name:10} {t:.5f}s")

    with open("results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["input", "n", "algorithm", "seconds"])
        w.writerows(results)

    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    for ax, kind in zip(axes, ["sorted", "reversed", "random"]):
        for name in ALGORITHMS:
            pts = [(n, t) for k, n, a, t in results if k == kind and a == name]
            if pts:
                ax.plot(*zip(*pts), marker="o", label=name)
        ax.set_title(f"{kind} input")
        ax.set_xlabel("n")
        ax.set_ylabel("time (s)")
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.legend()
    plt.tight_layout()
    plt.savefig("results.png", dpi=150)


if __name__ == "__main__":
    main()
