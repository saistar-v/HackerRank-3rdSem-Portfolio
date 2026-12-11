"""Unit tests for all 5 mandatory HackerRank portfolio solutions."""

import importlib.util
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parent.parent


def load_solution(folder_name: str):
    path = ROOT / folder_name / "solution.py"
    spec = importlib.util.spec_from_file_location(folder_name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class TestHackerRankPortfolio(unittest.TestCase):
    def test_diagonal_difference(self):
        mod = load_solution("01-diagonal-difference")
        self.assertEqual(mod.diagonalDifference([[11, 2, 4], [4, 5, 6], [10, 8, -12]]), 15)
        self.assertEqual(mod.diagonalDifference([[1, 2], [3, 4]]), 0)
        self.assertEqual(mod.diagonalDifference([[5]]), 0)

    def test_dynamic_array(self):
        mod = load_solution("02-dynamic-array")
        queries = [
            [1, 0, 5],
            [1, 1, 7],
            [1, 0, 3],
            [2, 1, 0],
            [2, 1, 1],
        ]
        self.assertEqual(mod.dynamicArray(2, queries), [7, 3])

    def test_time_conversion(self):
        mod = load_solution("03-time-conversion")
        self.assertEqual(mod.timeConversion("07:05:45PM"), "19:05:45")
        self.assertEqual(mod.timeConversion("12:01:00PM"), "12:01:00")
        self.assertEqual(mod.timeConversion("12:01:00AM"), "00:01:00")
        self.assertEqual(mod.timeConversion("12:00:00AM"), "00:00:00")
        self.assertEqual(mod.timeConversion("12:00:00PM"), "12:00:00")

    def test_compare_triplets(self):
        mod = load_solution("04-compare-the-triplets")
        self.assertEqual(mod.compareTriplets([5, 6, 7], [3, 6, 10]), [1, 1])
        self.assertEqual(mod.compareTriplets([17, 28, 30], [99, 16, 8]), [2, 1])
        self.assertEqual(mod.compareTriplets([1, 2, 3], [1, 2, 3]), [0, 0])

    def test_sparse_arrays(self):
        mod = load_solution("05-sparse-arrays")
        self.assertEqual(
            mod.matchingStrings(["aba", "baba", "aba", "xzxb"], ["aba", "xzxb", "ab"]),
            [2, 1, 0],
        )
        self.assertEqual(
            mod.matchingStrings(["def", "de", "fgh"], ["de", "lmn", "fgh"]),
            [1, 0, 1],
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
