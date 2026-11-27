import unittest
import triangle


class TriangleTestCase(unittest.TestCase):
    def test_area_regular_values(self):
        self.assertEqual(triangle.area(5, 4), 10)

    def test_area_zero_base(self):
        self.assertEqual(triangle.area(0, 4), 0)

    def test_area_zero_height(self):
        self.assertEqual(triangle.area(5, 0), 0)

    def test_area_fractional_values(self):
        self.assertAlmostEqual(triangle.area(2.5, 3.2), 4)

    def test_perimeter_regular_values(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_zero_side(self):
        self.assertEqual(triangle.perimeter(0, 4, 5), 9)

    def test_perimeter_fractional_values(self):
        self.assertAlmostEqual(triangle.perimeter(2.5, 3.5, 4), 10)


if __name__ == "__main__":
    unittest.main()
