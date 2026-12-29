import unittest
from itertools import permutations

from calc.cloud_median import median3


class Median3Test(unittest.TestCase):
    def test_order(self):
        for values in permutations((1, 3, 8)):
            with self.subTest(values=values):
                self.assertEqual(median3(*values), 3)

    def test_negative(self):
        self.assertEqual(median3(-3, -8, -1), -3)

    def test_duplicates(self):
        self.assertEqual(median3(2, 7, 2), 2)
        self.assertEqual(median3(7, 2, 7), 7)
