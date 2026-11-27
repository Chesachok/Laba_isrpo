import unittest
import math
import circle

result_test_area_positive_radius =  math.pi * 25
result_test_area_fractional_radius = math.pi * 6.25
result_test_perimeter_positive_radius = 2 * math.pi * 5
result_test_perimeter_fractional_radius =  2 * math.pi * 2.5

class CircleTestCase(unittest.TestCase):
    def test_area_positive_radius(self):
        self.assertAlmostEqual(circle.area(5), result_test_area_positive_radius)

    def test_area_zero_radius(self):
        self.assertEqual(circle.area(0), 0)

    def test_area_fractional_radius(self):
        self.assertAlmostEqual(circle.area(2.5), result_test_area_fractional_radius)

    def test_perimeter_positive_radius(self):
        self.assertAlmostEqual(circle.perimeter(5), result_test_perimeter_positive_radius)

    def test_perimeter_zero_radius(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_perimeter_fractional_radius(self):
        self.assertAlmostEqual(circle.perimeter(2.5), result_test_perimeter_fractional_radius)

    def test_area_negative_radius_raises_value_error(self):
        with self.assertRaises(ValueError):
            circle.area(-5)

    def test_perimeter_negative_radius_raises_value_error(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-5)

    def test_area_string_input_raises_type_error(self):
        with self.assertRaises(TypeError):
            circle.area("abc")

    def test_perimeter_string_input_raises_type_error(self):
        with self.assertRaises(TypeError):
            circle.perimeter("abc")


if __name__ == "__main__":
    unittest.main()
