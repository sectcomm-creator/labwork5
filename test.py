import unittest
import math

# Импорт всех модулей целиком
import circle
import square
import rectangle
import triangle

class CircleTestCase(unittest.TestCase):
    def test_zero_area(self):
        res = circle.area(0)
        self.assertEqual(res, 0)
    
    def test_area(self):
        res = circle.area(5)
        self.assertEqual(res, math.pi * 25)
    
    def test_zero_perimeter(self):
        res = circle.perimeter(0)
        self.assertEqual(res, 0)
    
    def test_perimeter(self):
        res = circle.perimeter(5)
        self.assertEqual(res, 2 * math.pi * 5)


class SquareTestCase(unittest.TestCase):
    def test_zero_area(self):
        res = square.area(0)
        self.assertEqual(res, 0)
    
    def test_area(self):
        res = square.area(5)
        self.assertEqual(res, 25)
    
    def test_zero_perimeter(self):
        res = square.perimeter(0)
        self.assertEqual(res, 0)
    
    def test_perimeter(self):
        res = square.perimeter(5)
        self.assertEqual(res, 20)


class RectangleTestCase(unittest.TestCase):
    def test_zero_area(self):
        res = rectangle.area(10, 0)
        self.assertEqual(res, 0)
    
    def test_area(self):
        res = rectangle.area(10, 5)
        self.assertEqual(res, 50)
    
    def test_zero_perimeter(self):
        res = rectangle.perimeter(0, 0)
        self.assertEqual(res, 0)
    
    def test_perimeter(self):
        res = rectangle.perimeter(10, 5)
        self.assertEqual(res, 30)


class TriangleTestCase(unittest.TestCase):
    def test_zero_area(self):
        res = triangle.area(10, 0)
        self.assertEqual(res, 0)
    
    def test_area(self):
        res = triangle.area(10, 5)
        self.assertEqual(res, 25)
    
    def test_zero_perimeter(self):
        res = triangle.perimeter(0, 0, 0)
        self.assertEqual(res, 0)
    
    def test_perimeter(self):
        res = triangle.perimeter(3, 4, 5)
        self.assertEqual(res, 12)


if __name__ == '__main__':
    unittest.main(verbosity=2)