import random
import unittest

from island_counter import (count_islands_bfs, count_islands_dfs,
                            label_islands, parse_grid)

BOTH = [count_islands_bfs, count_islands_dfs]

EXAMPLE = """
11000
11000
00100
00011
"""


class TestIslands(unittest.TestCase):
    def test_example(self):
        grid = parse_grid(EXAMPLE)
        for f in BOTH:
            self.assertEqual(f(grid), 3)

    def test_empty(self):
        for f in BOTH:
            self.assertEqual(f([]), 0)
            self.assertEqual(f([[]]), 0)

    def test_all_water(self):
        for f in BOTH:
            self.assertEqual(f([[0] * 5 for _ in range(5)]), 0)

    def test_all_land(self):
        for f in BOTH:
            self.assertEqual(f([[1] * 5 for _ in range(5)]), 1)

    def test_single_cell(self):
        for f in BOTH:
            self.assertEqual(f([[1]]), 1)
            self.assertEqual(f([[0]]), 0)

    def test_diagonal_connectivity(self):
        grid = parse_grid("10\n01")
        for f in BOTH:
            self.assertEqual(f(grid), 2)
            self.assertEqual(f(grid, diagonal=True), 1)

    def test_checkerboard(self):
        grid = [[(r + c) % 2 for c in range(6)] for r in range(6)]
        for f in BOTH:
            self.assertEqual(f(grid), 18)
            self.assertEqual(f(grid, diagonal=True), 1)

    def test_large_grid_no_recursion_error(self):
        grid = [[1] * 500 for _ in range(500)]
        for f in BOTH:
            self.assertEqual(f(grid), 1)

    def test_input_not_modified(self):
        grid = parse_grid(EXAMPLE)
        copy = [row[:] for row in grid]
        for f in BOTH:
            f(grid)
        self.assertEqual(grid, copy)

    def test_labels(self):
        labels, count = label_islands(parse_grid(EXAMPLE))
        self.assertEqual(count, 3)
        self.assertEqual(labels[0][0], 1)
        self.assertEqual(labels[2][2], 2)
        self.assertEqual(labels[3][4], 3)
        self.assertEqual(labels[0][4], 0)

    def test_bfs_matches_dfs_random(self):
        random.seed(11)
        for _ in range(100):
            rows, cols = random.randint(1, 15), random.randint(1, 15)
            grid = [[int(random.random() < 0.5) for _ in range(cols)] for _ in range(rows)]
            for diag in (False, True):
                self.assertEqual(count_islands_bfs(grid, diag), count_islands_dfs(grid, diag))


if __name__ == "__main__":
    unittest.main()
