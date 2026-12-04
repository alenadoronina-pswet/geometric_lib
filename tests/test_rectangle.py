import unittest

import rectangle


class RectangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(rectangle.area(3, 5), 15)

    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(3, 5), 16)


if __name__ == "__main__":
    unittest.main()