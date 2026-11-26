import csv
import random
import time

import matplotlib.pyplot as plt

from insertion_sort import insertion_sort, merge_sort

SIZES = [100, 250, 500, 1000, 2000, 3000, 4000, 5000]
REPEATS = 3


def make_input(kind, n):
    data = list(range(n))
    if kind == "reversed":
        data.reverse()
    elif kind == "random":
        random.seed(n)
        random.shuffle(data)
    return data


def best_time(func, data):
    best = float("inf")
    for _ in range(REPEATS):
        start = time.perf_counter()
        func(data)
        best = min(best, time.perf_counter() - start)
    return best


def main():
    rows = []
    for kind in ["sorted", "reversed", "random"]:
        for n in SIZES:
            data = make_input(kind, n)
            _, comps, shifts = insertion_sort(data)
            t_ins = best_time(insertion_sort, data)
            t_merge = best_time(merge_sort, data)
            rows.append((kind, n, comps, shifts, t_ins, t_merge))
            print(f"{kind:9} n={n:5} comps={comps:9} shifts={shifts:9} "
                  f"insertion={t_ins:.5f}s merge={t_merge:.5f}s")

    with open("results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["input", "n", "comparisons", "shifts",
                    "insertion_seconds", "merge_seconds"])
        w.writerows(rows)

    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    for ax, kind in zip(axes, ["sorted", "reversed", "random"]):
        pts = [r for r in rows if r[0] == kind]
        ns = [r[1] for r in pts]
        ts = [r[4] for r in pts]
        c_lin = ts[-1] / ns[-1]
        c_quad = ts[-1] / ns[-1] ** 2
        ax.plot(ns, ts, "o-", label="insertion sort")
        ax.plot(ns, [c_lin * n for n in ns], "--", label="c * n")
        ax.plot(ns, [c_quad * n * n for n in ns], ":", label="c * n^2")
        ax.set_title(f"{kind} input")
        ax.set_xlabel("n")
        ax.set_ylabel("time (s)")
        ax.legend()
    plt.tight_layout()
    plt.savefig("insertion_vs_curves.png", dpi=150)

    plt.figure(figsize=(6, 4))
    pts = [r for r in rows if r[0] == "random"]
    plt.plot([r[1] for r in pts], [r[4] for r in pts], "o-", label="insertion sort")
    plt.plot([r[1] for r in pts], [r[5] for r in pts], "o-", label="merge sort")
    plt.title("random input")
    plt.xlabel("n")
    plt.ylabel("time (s)")
    plt.legend()
    plt.tight_layout()
    plt.savefig("insertion_vs_merge.png", dpi=150)


if __name__ == "__main__":
    main()
