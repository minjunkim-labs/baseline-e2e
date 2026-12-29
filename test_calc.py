import unittest

from test_cloud_median import Median3Test
from calc import add, double_dcloud, triple_clocal, triple_ccloud, quadruple_dproj, quintuple_dlocal, sextuple_ccloud281, septuple_clocal282, octuple_dcloud282, nonuple_dproj282, decuple_cproj282, undecuple_dlocal282, clamp_gap283, duodecuple_dcloud284, tredecuple_auto2151
from calc.cloud_distance import distance
from test_agy_span import AgySpanTest  # noqa: F401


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


class QuadrupleDprojTest(unittest.TestCase):
    def test_quadruple_dproj(self):
        self.assertEqual(quadruple_dproj(3), 12)
        self.assertEqual(quadruple_dproj(-2), -8)
        self.assertEqual(quadruple_dproj(0), 0)


class QuintupleDlocalTest(unittest.TestCase):
    def test_quintuple_dlocal(self):
        self.assertEqual(quintuple_dlocal(3), 15)
        self.assertEqual(quintuple_dlocal(-2), -10)
        self.assertEqual(quintuple_dlocal(0), 0)


class SextupleCcloud281Test(unittest.TestCase):
    def test_sextuple_ccloud281(self):
        self.assertEqual(sextuple_ccloud281(3), 18)
        self.assertEqual(sextuple_ccloud281(-2), -12)
        self.assertEqual(sextuple_ccloud281(0), 0)


class SeptupleCcloud282Test(unittest.TestCase):
    def test_septuple_ccloud282(self):
        from calc import septuple_ccloud282

        self.assertEqual(septuple_ccloud282(3), 21)
        self.assertEqual(septuple_ccloud282(-2), -14)
        self.assertEqual(septuple_ccloud282(0), 0)


class SeptupleClocal282Test(unittest.TestCase):
    def test_septuple_clocal282(self):
        self.assertEqual(septuple_clocal282(3), 21)
        self.assertEqual(septuple_clocal282(-2), -14)
        self.assertEqual(septuple_clocal282(0), 0)


class OctupleDcloud282Test(unittest.TestCase):
    def test_octuple_dcloud282(self):
        self.assertEqual(octuple_dcloud282(3), 24)
        self.assertEqual(octuple_dcloud282(-2), -16)
        self.assertEqual(octuple_dcloud282(0), 0)


class NonupleDproj282Test(unittest.TestCase):
    def test_nonuple_dproj282(self):
        self.assertEqual(nonuple_dproj282(3), 27)
        self.assertEqual(nonuple_dproj282(-2), -18)
        self.assertEqual(nonuple_dproj282(0), 0)


class DecupleCproj282Test(unittest.TestCase):
    def test_decuple_cproj282(self):
        self.assertEqual(decuple_cproj282(3), 30)
        self.assertEqual(decuple_cproj282(-2), -20)
        self.assertEqual(decuple_cproj282(0), 0)


class UndecupleDlocal282Test(unittest.TestCase):
    def test_undecuple_dlocal282(self):
        self.assertEqual(undecuple_dlocal282(3), 33)
        self.assertEqual(undecuple_dlocal282(-2), -22)
        self.assertEqual(undecuple_dlocal282(0), 0)


class ClampGap283Test(unittest.TestCase):
    def test_clamp_gap283(self):
        self.assertEqual(clamp_gap283(2, 0, 3), 2)
        self.assertEqual(clamp_gap283(-1, 0, 3), 0)
        self.assertEqual(clamp_gap283(5, 0, 3), 3)

    def test_clamp_gap283_boundary(self):
        self.assertEqual(clamp_gap283(0, 0, 3), 0)
        self.assertEqual(clamp_gap283(3, 0, 3), 3)
        self.assertEqual(clamp_gap283(2, 2, 2), 2)
        self.assertEqual(clamp_gap283(1, 2, 2), 2)
        self.assertEqual(clamp_gap283(3, 2, 2), 2)

    def test_clamp_gap283_invalid_range(self):
        with self.assertRaises(ValueError):
            clamp_gap283(1, 3, 0)


class DuodecupleDcloud284Test(unittest.TestCase):
    def test_duodecuple_dcloud284(self):
        self.assertEqual(duodecuple_dcloud284(3), 36)
        self.assertEqual(duodecuple_dcloud284(-2), -24)
        self.assertEqual(duodecuple_dcloud284(0), 0)


class TredecupleAuto2151Test(unittest.TestCase):
    def test_tredecuple_auto2151(self):
        self.assertEqual(tredecuple_auto2151(3), 39)
        self.assertEqual(tredecuple_auto2151(-2), -26)
        self.assertEqual(tredecuple_auto2151(0), 0)


class CloudDistanceTest(unittest.TestCase):
    def test_distance(self):
        self.assertEqual(distance(7, -2), 9)

    def test_distance_reversed_order(self):
        self.assertEqual(distance(-2, 7), 9)

    def test_distance_negative(self):
        self.assertEqual(distance(-3, -8), 5)

    def test_distance_same_input(self):
        self.assertEqual(distance(4, 4), 0)
        self.assertEqual(distance(-4, -4), 0)


if __name__ == "__main__":
    unittest.main()
