import random
import unittest

from insertion_sort import insertion_sort, merge_sort


class TestInsertionSort(unittest.TestCase):
    def test_reversed_counts(self):
        result, comps, shifts = insertion_sort([4, 3, 2, 1])
        self.assertEqual(result, [1, 2, 3, 4])
        self.assertEqual(comps, 6)
        self.assertEqual(shifts, 6)

    def test_sorted_counts(self):
        result, comps, shifts = insertion_sort([1, 2, 3, 4])
        self.assertEqual(result, [1, 2, 3, 4])
        self.assertEqual(comps, 3)
        self.assertEqual(shifts, 0)

    def test_worst_case_formula(self):
        n = 50
        _, comps, shifts = insertion_sort(list(range(n, 0, -1)))
        self.assertEqual(shifts, n * (n - 1) // 2)
        self.assertEqual(comps, n * (n - 1) // 2)

    def test_best_case_formula(self):
        n = 50
        _, comps, shifts = insertion_sort(list(range(n)))
        self.assertEqual(comps, n - 1)
        self.assertEqual(shifts, 0)

    def test_empty_and_single(self):
        self.assertEqual(insertion_sort([])[0], [])
        self.assertEqual(insertion_sort([5])[0], [5])

    def test_duplicates(self):
        self.assertEqual(insertion_sort([2, 1, 2, 1, 3])[0], [1, 1, 2, 2, 3])

    def test_random_matches_sorted(self):
        random.seed(3)
        for _ in range(30):
            data = [random.randint(-50, 50) for _ in range(random.randint(0, 100))]
            self.assertEqual(insertion_sort(data)[0], sorted(data))
            self.assertEqual(merge_sort(data), sorted(data))

    def test_input_not_modified(self):
        data = [3, 1, 2]
        insertion_sort(data)
        self.assertEqual(data, [3, 1, 2])


if __name__ == "__main__":
    unittest.main()
