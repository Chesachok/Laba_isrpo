import unittest
import math
import circle


class CircleTestCase(unittest.TestCase):
    def test_area_positive_radius(self):
        self.assertAlmostEqual(circle.area(5), math.pi * 25)

    def test_area_zero_radius(self):
        self.assertEqual(circle.area(0), 0)

    def test_area_fractional_radius(self):
        self.assertAlmostEqual(circle.area(2.5), math.pi * 6.25)

    def test_perimeter_positive_radius(self):
        self.assertAlmostEqual(circle.perimeter(5), 2 * math.pi * 5)

    def test_perimeter_zero_radius(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_perimeter_fractional_radius(self):
        self.assertAlmostEqual(circle.perimeter(2.5), 2 * math.pi * 2.5)


if __name__ == "__main__":
    unittest.main()
