import unittest
import math
import circle
import square
import rectangle
import triangle


class CircleTestCase(unittest.TestCase):

    def test_area(self):
        self.assertAlmostEqual(circle.area(5), 25 * math.pi)

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(5), 10 * math.pi)


class SquareTestCase(unittest.TestCase):

    def test_area(self):
        self.assertEqual(square.area(5), 25)

    def test_perimeter(self):
        self.assertEqual(square.perimeter(5), 20)


class RectangleTestCase(unittest.TestCase):

    def test_area(self):
        self.assertEqual(rectangle.area(5, 10), 50)

    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(5, 10), 30)


class TriangleTestCase(unittest.TestCase):

    def test_area(self):
        self.assertEqual(triangle.area(6, 4), 12)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)


if __name__ == "__main__":
    unittest.main()