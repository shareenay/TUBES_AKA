import unittest

from binomial.iterative import iterative
from binomial.recursive import recursive, recursive_count


class TestBinomial(unittest.TestCase):
    def test_known_values(self):
        cases = [(10, 3, 120), (5, 2, 10), (0, 0, 1), (6, 0, 1), (6, 6, 1),
                 (6, 7, 0), (5, -1, 0), (20, 10, 184756), (30, 15, 155117520)]
        for n, k, want in cases:
            with self.subTest(n=n, k=k):
                self.assertEqual(iterative(n, k), want)
                if n <= 22:
                    self.assertEqual(recursive(n, k), want)

    def test_iterative_equals_recursive(self):
        for n in range(0, 17):
            for k in range(0, n + 1):
                self.assertEqual(iterative(n, k), recursive(n, k))

    def test_call_count(self):
        for n in range(1, 15):
            for k in range(0, n + 1):
                v, calls = recursive_count(n, k)
                self.assertEqual(calls, 2 * v - 1)

    def test_large(self):
        self.assertEqual(iterative(100, 50), 100891344545564193334812497256)

    def test_deep_recursion(self):
        self.assertEqual(recursive(300, 1), 300)


if __name__ == "__main__":
    unittest.main()
