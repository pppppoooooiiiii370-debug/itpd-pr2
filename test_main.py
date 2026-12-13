import unittest
from main import add, subtract, multiply, divide, average

class TestCalculator(unittest.TestCase):

    # --- 1. Корректные данные (3 теста) ---
    def test_add_positive(self):
        """Проверка сложения двух положительных чисел"""
        self.assertEqual(add(5, 5), 10)

    def test_multiply_numbers(self):
        """Проверка умножения"""
        self.assertEqual(multiply(4, 3), 12)

    def test_average_ok(self):
        """Проверка среднего арифметического для корректного списка"""
        self.assertEqual(average([1, 2, 3, 4]), 2.5)

    # --- 2. Ошибочные и граничные сценарии (2 теста) ---
    def test_divide_by_zero(self):
        """Проверка, что при делении на ноль вызывается исключение"""
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    def test_average_empty(self):
        """Проверка, что пустой список вызывает ошибку ValueError"""
        with self.assertRaises(ValueError):
            average([])

if __name__ == "__main__":
    unittest.main()