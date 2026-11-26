import csv
import time

import matplotlib.pyplot as plt
import numpy as np

from island_counter import count_islands_bfs, count_islands_dfs, label_islands

SIDES = [100, 200, 400, 800, 1200]
LAND_PROBABILITY = 0.4
REPEATS = 3


def make_grid(side, p, seed=0):
    rng = np.random.default_rng(seed)
    return (rng.random((side, side)) < p).astype(int).tolist()


def best_time(func, grid):
    best = float("inf")
    for _ in range(REPEATS):
        start = time.perf_counter()
        func(grid)
        best = min(best, time.perf_counter() - start)
    return best


def main():
    rows = []
    for side in SIDES:
        grid = make_grid(side, LAND_PROBABILITY, seed=side)
        islands = count_islands_bfs(grid)
        t_bfs = best_time(count_islands_bfs, grid)
        t_dfs = best_time(count_islands_dfs, grid)
        rows.append((side, side * side, islands, t_bfs, t_dfs))
        print(f"{side}x{side} cells={side * side:8} islands={islands:7} "
              f"bfs={t_bfs:.4f}s dfs={t_dfs:.4f}s")

    with open("results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["side", "cells", "islands", "bfs_seconds", "dfs_seconds"])
        w.writerows(rows)

    plt.figure(figsize=(6.5, 4.2))
    cells = [r[1] for r in rows]
    plt.plot(cells, [r[3] for r in rows], "o-", label="BFS")
    plt.plot(cells, [r[4] for r in rows], "o-", label="DFS")
    plt.xlabel("number of cells (rows x cols)")
    plt.ylabel("time (s)")
    plt.title("Counting islands: time grows linearly with cells")
    plt.legend()
    plt.tight_layout()
    plt.savefig("islands_time.png", dpi=150)

    small = make_grid(30, 0.45, seed=7)
    labels, count = label_islands(small)
    arr = np.array(labels, dtype=float)
    arr[arr == 0] = np.nan
    plt.figure(figsize=(5, 5))
    plt.imshow(arr, cmap="tab20", interpolation="nearest")
    plt.title(f"30x30 grid, {count} islands (white = water)")
    plt.axis("off")
    plt.tight_layout()
    plt.savefig("islands_example.png", dpi=150)


if __name__ == "__main__":
    main()
