import unittest

from calc import add, double_dcloud


class AddTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)


class DoubleDcloudTest(unittest.TestCase):
    def test_double_dcloud(self):
        self.assertEqual(double_dcloud(3), 6)
        self.assertEqual(double_dcloud(-2), -4)
        self.assertEqual(double_dcloud(0), 0)


if __name__ == "__main__":
    unittest.main()
