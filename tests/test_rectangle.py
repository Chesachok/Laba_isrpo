import unittest
import rectangle

class RectangleTestCase(unittest.TestCase):
    def test_area_positive_sides(self):
        self.assertEqual(rectangle.area(5, 6), 30)

    def test_area_zero_side(self):
        self.assertEqual(rectangle.area(0, 6), 0)

    def test_area_fractional_sides(self):
        self.assertAlmostEqual(rectangle.area(2.5, 4.2), 10.5)

    def test_perimeter_positive_sides(self):
        self.assertEqual(rectangle.perimeter(5, 6), 22)

    def test_perimeter_zero_side(self):
        self.assertEqual(rectangle.perimeter(0, 6), 12)

    def test_perimeter_fractional_sides(self):
        self.assertAlmostEqual(rectangle.perimeter(2.5, 4.2), 13.4)

    def test_area_negative_side_raises_value_error(self):
        with self.assertRaises(ValueError):
            rectangle.area(-5, 6)

    def test_perimeter_negative_side_raises_value_error(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(-5, 6)

    def test_area_string_input_raises_type_error(self):
        with self.assertRaises(TypeError):
            rectangle.area("abc")

    def test_perimeter_string_input_raises_type_error(self):
        with self.assertRaises(TypeError):
            rectangle.perimeter("abc")


if __name__ == "__main__":
    unittest.main()
