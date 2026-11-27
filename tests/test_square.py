import unittest
import square


class SquareTestCase(unittest.TestCase):
    def test_area_regular_side(self):
        self.assertEqual(square.area(5), 25)

    def test_area_zero_side(self):
        self.assertEqual(square.area(0), 0)

    def test_area_fractional_side(self):
        self.assertAlmostEqual(square.area(2.5), 6.25)

    def test_perimeter_regular_side(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_perimeter_zero_side(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_perimeter_fractional_side(self):
        self.assertAlmostEqual(square.perimeter(2.5), 10)


if __name__ == "__main__":
    unittest.main()
