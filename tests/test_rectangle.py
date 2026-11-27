import unittest
import rectangle


class RectangleTestCase(unittest.TestCase):
    def test_area_regular_values(self):
        self.assertEqual(rectangle.area(5, 6), 30)

    def test_area_zero_side(self):
        self.assertEqual(rectangle.area(0, 6), 0)

    def test_area_fractional_sides(self):
        self.assertAlmostEqual(rectangle.area(2.5, 4), 10)

    def test_perimeter_regular_values(self):
        self.assertEqual(rectangle.perimeter(5, 6), 22)

    def test_perimeter_zero_side(self):
        self.assertEqual(rectangle.perimeter(0, 6), 12)

    def test_perimeter_fractional_sides(self):
        self.assertAlmostEqual(rectangle.perimeter(2.5, 4), 13)


if __name__ == "__main__":
    unittest.main()
