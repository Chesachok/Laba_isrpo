import unittest
import triangle


class TriangleTestCase(unittest.TestCase):
    def test_area_positive_values(self):
        self.assertEqual(triangle.area(5, 4), 10)

    def test_area_zero_base(self):
        self.assertEqual(triangle.area(0, 4), 0)

    def test_area_zero_height(self):
        self.assertEqual(triangle.area(5, 0), 0)

    def test_area_fractional_values(self):
        self.assertAlmostEqual(triangle.area(2.5, 4.2), 5.25)

    def test_perimeter_positive_sides(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_zero_side(self):
        self.assertEqual(triangle.perimeter(0, 4, 5), 9)

    def test_perimeter_fractional_sides(self):
        self.assertAlmostEqual(triangle.perimeter(1.5, 2.5, 3.5), 7.5)

    def test_area_negative_base_or_height_raises_value_error(self):
        for base, height in [(-5, 4), (5, -4)]:
            with self.subTest(base=base, height=height):
                with self.assertRaises(ValueError):
                    triangle.area(base, height)

    def test_perimeter_negative_side_raises_value_error(self):
        for a, b, c in [(-3, 4, 5), (3, -4, 5), (3, 4, -5)]:
            with self.subTest(a=a, b=b, c=c):
                with self.assertRaises(ValueError):
                    triangle.perimeter(a, b, c)

    def test_area_string_input_raises_type_error(self):
        with self.assertRaises(TypeError):
            triangle.area("abc", 4)

    def test_perimeter_string_inputs_characterizes_concatenation(self):
        # Characterization of current behavior; likely unintended for geometry.
        self.assertEqual(triangle.perimeter("a", "b", "c"), "abc")


if __name__ == "__main__":
    unittest.main()
