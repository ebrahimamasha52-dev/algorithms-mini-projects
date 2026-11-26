import random
import unittest

from sorts import insertion_sort, merge_sort, quick_sort, python_sorted

ALGOS = [insertion_sort, merge_sort, quick_sort, python_sorted]


class TestSorts(unittest.TestCase):
    def check(self, data):
        for f in ALGOS:
            self.assertEqual(f(data), sorted(data), f.__name__)

    def test_empty(self):
        self.check([])

    def test_single(self):
        self.check([7])

    def test_sorted(self):
        self.check(list(range(50)))

    def test_reversed(self):
        self.check(list(range(50, 0, -1)))

    def test_duplicates(self):
        self.check([3, 1, 3, 2, 1, 3, 2, 2])

    def test_negatives(self):
        self.check([-5, 3, 0, -1, 10, -10])

    def test_random(self):
        random.seed(1)
        for _ in range(20):
            self.check([random.randint(-100, 100) for _ in range(random.randint(0, 200))])

    def test_input_not_modified(self):
        data = [3, 1, 2]
        for f in ALGOS:
            f(data)
        self.assertEqual(data, [3, 1, 2])


if __name__ == "__main__":
    unittest.main()
