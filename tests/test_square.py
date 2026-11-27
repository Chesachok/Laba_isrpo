import unittest
import square


class SquareTestCase(unittest.TestCase):
    def test_area_positive_side(self):
        self.assertEqual(square.area(5), 25)

    def test_area_zero_side(self):
        self.assertEqual(square.area(0), 0)

    def test_area_fractional_side(self):
        self.assertAlmostEqual(square.area(2.5), 6.25)

    def test_perimeter_positive_side(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_perimeter_zero_side(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_perimeter_fractional_side(self):
        self.assertAlmostEqual(square.perimeter(2.5), 10)

    def test_area_negative_side_raises_value_error(self):
        with self.assertRaises(ValueError):
            square.area(-5)

    def test_perimeter_negative_side_raises_value_error(self):
        with self.assertRaises(ValueError):
            square.perimeter(-5)

    def test_area_string_input_raises_type_error(self):
        with self.assertRaises(TypeError):
            square.area("abc")

    def test_perimeter_string_input_characterizes_repetition(self):
        # Characterization of current behavior; likely unintended for geometry.
        self.assertEqual(square.perimeter("x"), "xxxx")


if __name__ == "__main__":
    unittest.main()
