import unittest

from calc.agy_span import span3


class AgySpanTest(unittest.TestCase):
    def test_span3_ordering(self):
        self.assertEqual(span3(1, 5, 3), 5)
        self.assertEqual(span3(5, 1, 3), 4)
        self.assertEqual(span3(3, 5, 1), 4)
        self.assertEqual(span3(1, 3, 5), 4)
        self.assertEqual(span3(5, 3, 1), 4)

    def test_span3_negative(self):
        self.assertEqual(span3(-10, -2, -5), 8)
        self.assertEqual(span3(-4, 0, 7), 11)
        self.assertEqual(span3(-7, 2, -1), 9)

    def test_span3_duplicates(self):
        self.assertEqual(span3(4, 4, 9), 5)
        self.assertEqual(span3(9, 4, 4), 5)
        self.assertEqual(span3(-3, -3, 2), 5)
        self.assertEqual(span3(6, 6, 6), 0)
        self.assertEqual(span3(-5, -5, -5), 0)
        self.assertEqual(span3(0, 0, 0), 0)


if __name__ == "__main__":
    unittest.main()
