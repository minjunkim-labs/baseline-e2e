import unittest

from calc import add, double_dcloud, triple_clocal, triple_ccloud


class AddTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)


class DoubleDcloudTest(unittest.TestCase):
    def test_double_dcloud(self):
        self.assertEqual(double_dcloud(3), 6)
        self.assertEqual(double_dcloud(-2), -4)
        self.assertEqual(double_dcloud(0), 0)


class TripleClocalTest(unittest.TestCase):
    def test_triple_clocal(self):
        self.assertEqual(triple_clocal(3), 9)
        self.assertEqual(triple_clocal(-2), -6)
        self.assertEqual(triple_clocal(0), 0)


class TripleCcloudTest(unittest.TestCase):
    def test_triple_ccloud(self):
        self.assertEqual(triple_ccloud(3), 9)
        self.assertEqual(triple_ccloud(-2), -6)
        self.assertEqual(triple_ccloud(0), 0)


if __name__ == "__main__":
    unittest.main()
