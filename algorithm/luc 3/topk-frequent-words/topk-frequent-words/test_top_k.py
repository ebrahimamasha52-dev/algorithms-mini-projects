import random
import unittest

from top_k import tokenize, count_words, top_k_heap, top_k_sort


class TestTopK(unittest.TestCase):
    def test_slide_example(self):
        counts = count_words(tokenize("to be or not to be"))
        self.assertEqual(counts, {"to": 2, "be": 2, "or": 1, "not": 1})
        self.assertEqual(top_k_heap(counts, 2), [("be", 2), ("to", 2)])

    def test_k_larger_than_unique(self):
        counts = {"a": 3, "b": 1}
        self.assertEqual(top_k_heap(counts, 10), [("a", 3), ("b", 1)])

    def test_k_zero_and_negative(self):
        self.assertEqual(top_k_heap({"a": 1}, 0), [])
        self.assertEqual(top_k_heap({"a": 1}, -2), [])

    def test_empty(self):
        self.assertEqual(top_k_heap({}, 5), [])
        self.assertEqual(count_words(tokenize("")), {})

    def test_ties_broken_alphabetically(self):
        counts = {"d": 2, "b": 2, "c": 2, "a": 2}
        self.assertEqual(top_k_heap(counts, 3), [("a", 2), ("b", 2), ("c", 2)])

    def test_case_and_punctuation(self):
        self.assertEqual(tokenize("Hello, hello! World."), ["hello", "hello", "world"])

    def test_matches_full_sort(self):
        random.seed(5)
        for _ in range(50):
            words = [str(random.randint(0, 30)) for _ in range(random.randint(0, 300))]
            counts = count_words(words)
            k = random.randint(0, 15)
            self.assertEqual(top_k_heap(counts, k), top_k_sort(counts, k))


if __name__ == "__main__":
    unittest.main()
