import unittest
import math

import circle
import square
import rectangle
import triangle

class TestTriangle(unittest.TestCase):

    def test_area_zero_a(self):
        self.assertEqual(triangle.area(0, 7), 0)

    def test_area_zero_h(self):
        self.assertEqual(triangle.area(9, 0), 0)

    def test_area_zeros(self):
        self.assertEqual(triangle.area(0, 0), 0)

    def test_area_7_4(self):
        self.assertEqual(triangle.area(7, 4), 14)

    def test_area_6_6(self):
        self.assertEqual(triangle.area(6, 6), 18)

    def test_area_float(self):
        self.assertAlmostEqual(triangle.area(3.5, 2.4), 4.2)

    def test_area_big(self):
        self.assertEqual(triangle.area(400, 600), 120000)

    def test_perimeter_zeros(self):
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)

    def test_perimeter_6_8_10(self):
        self.assertEqual(triangle.perimeter(6, 8, 10), 24)

    def test_perimeter_same(self):
        self.assertEqual(triangle.perimeter(7, 7, 7), 21)

    def test_perimeter_two_same(self):
        self.assertEqual(triangle.perimeter(8, 8, 5), 21)

    def test_perimeter_float(self):
        self.assertAlmostEqual(triangle.perimeter(3.2, 4.5, 5.6), 13.3)

    def test_perimeter_other_order(self):
        self.assertEqual(triangle.perimeter(10, 6, 8), 24)

    def test_perimeter_big(self):
        self.assertEqual(triangle.perimeter(30, 40, 50), 120)

class TestCircle(unittest.TestCase):

    def test_area_0(self):
        self.assertAlmostEqual(circle.area(0), 0)

    def test_area_3(self):
        self.assertAlmostEqual(circle.area(3), 9 * math.pi)

    def test_area_6(self):
        self.assertAlmostEqual(circle.area(6), 36 * math.pi)

    def test_area_8(self):
        self.assertAlmostEqual(circle.area(8), 64 * math.pi)

    def test_area_float(self):
        self.assertAlmostEqual(circle.area(3.5), 12.25 * math.pi)

    def test_area_small(self):
        self.assertAlmostEqual(circle.area(0.2), 0.04 * math.pi)

    def test_area_big(self):
        self.assertAlmostEqual(circle.area(500), 250000 * math.pi)

    def test_perimeter_0(self):
        self.assertAlmostEqual(circle.perimeter(0), 0)

    def test_perimeter_2(self):
        self.assertAlmostEqual(circle.perimeter(2), 4 * math.pi)

    def test_perimeter_7(self):
        self.assertAlmostEqual(circle.perimeter(7), 14 * math.pi)

    def test_perimeter_12(self):
        self.assertAlmostEqual(circle.perimeter(12), 24 * math.pi)

    def test_perimeter_float(self):
        self.assertAlmostEqual(circle.perimeter(4.5), 9 * math.pi)

    def test_perimeter_small(self):
        self.assertAlmostEqual(circle.perimeter(0.05), 0.1 * math.pi)

    def test_perimeter_big(self):
        self.assertAlmostEqual(circle.perimeter(2000), 4000 * math.pi)


class TestSquare(unittest.TestCase):

    def test_area_0(self):
        self.assertEqual(square.area(0), 0)

    def test_area_2(self):
        self.assertEqual(square.area(2), 4)

    def test_area_7(self):
        self.assertEqual(square.area(7), 49)

    def test_area_12(self):
        self.assertEqual(square.area(12), 144)

    def test_area_float(self):
        self.assertAlmostEqual(square.area(1.7), 2.89)

    def test_area_small(self):
        self.assertAlmostEqual(square.area(0.05), 0.0025)

    def test_area_big(self):
        self.assertEqual(square.area(3000), 9000000)

    def test_perimeter_0(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_perimeter_2(self):
        self.assertEqual(square.perimeter(2), 8)

    def test_perimeter_6(self):
        self.assertEqual(square.perimeter(6), 24)

    def test_perimeter_15(self):
        self.assertEqual(square.perimeter(15), 60)

    def test_perimeter_float(self):
        self.assertAlmostEqual(square.perimeter(3.7), 14.8)

    def test_perimeter_small(self):
        self.assertAlmostEqual(square.perimeter(0.03), 0.12)

    def test_perimeter_big(self):
        self.assertEqual(square.perimeter(5000), 20000)


class TestRectangle(unittest.TestCase):

    def test_area_zero(self):
        self.assertEqual(rectangle.area(0, 8), 0)

    def test_area_zeros(self):
        self.assertEqual(rectangle.area(0, 0), 0)

    def test_area_7_9(self):
        self.assertEqual(rectangle.area(7, 9), 63)

    def test_area_same(self):
        self.assertEqual(rectangle.area(6, 6), 36)

    def test_area_float(self):
        self.assertAlmostEqual(rectangle.area(1.5, 4.2), 6.3)

    def test_area_reverse(self):
        self.assertEqual(rectangle.area(9, 7), 63)

    def test_area_big(self):
        self.assertEqual(rectangle.area(3000, 4000), 12000000)

    def test_perimeter_zero(self):
        self.assertEqual(rectangle.perimeter(0, 7), 14)

    def test_perimeter_zeros(self):
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_perimeter_6_8(self):
        self.assertEqual(rectangle.perimeter(6, 8), 28)

    def test_perimeter_same(self):
        self.assertEqual(rectangle.perimeter(9, 9), 36)

    def test_perimeter_float(self):
        self.assertAlmostEqual(rectangle.perimeter(3.4, 5.7), 18.2)

    def test_perimeter_reverse(self):
        self.assertEqual(rectangle.perimeter(8, 6), 28)

    def test_perimeter_big(self):
        self.assertEqual(rectangle.perimeter(2000, 7000), 18000)

class TestIncorrectInput(unittest.TestCase):

    def test_circle_negative_area(self):
        with self.assertRaises(ValueError):
            circle.area(-5)

    def test_circle_negative_perimeter(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-7)

    def test_square_negative_area(self):
        with self.assertRaises(ValueError):
            square.area(-4)

    def test_square_negative_perimeter(self):
        with self.assertRaises(ValueError):
            square.perimeter(-8)

    def test_square_perimeter_str(self):
        with self.assertRaises(TypeError):
            square.perimeter("abc")

    def test_rectangle_negative_area(self):
        with self.assertRaises(ValueError):
            rectangle.area(-3, 7)

    def test_rectangle_negative_perimeter(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(5, -8)

    def test_rectangle_area_str(self):
        with self.assertRaises(TypeError):
            rectangle.area("abc", 3)

    def test_triangle_negative_area(self):
        with self.assertRaises(ValueError):
            triangle.area(6, -4)

    def test_triangle_negative_perimeter(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(-3, 4, 5)

    def test_triangle_wrong_sides(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(2, 3, 10)

    def test_triangle_perimeter_str(self):
        with self.assertRaises(TypeError):
            triangle.perimeter("a", "b", "c")

if __name__ == "__main__":
    unittest.main()