import unittest

import square


class SquareTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(square.area(3), 9)

    def test_perimeter(self):
        self.assertEqual(square.perimeter(3), 12)


if __name__ == "__main__":
    unittest.main()