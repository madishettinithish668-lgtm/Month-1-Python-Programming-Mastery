"""Unit tests for calculator module."""

import unittest
from pathlib import Path
import tempfile

from modules.calculator import Calculator


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.history_file = Path(self.temp_dir.name) / "history.json"
        self.calculator = Calculator(history_file=self.history_file)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add(self):
        self.assertEqual(self.calculator.add(10, 5), 15)

    def test_subtract(self):
        self.assertEqual(self.calculator.subtract(10, 5), 5)

    def test_multiply(self):
        self.assertEqual(self.calculator.multiply(10, 5), 50)

    def test_divide(self):
        self.assertEqual(self.calculator.divide(10, 5), 2)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            self.calculator.divide(10, 0)

    def test_square_root(self):
        self.assertEqual(self.calculator.square_root(25), 5)

    def test_square_root_negative(self):
        with self.assertRaises(ValueError):
            self.calculator.square_root(-4)


if __name__ == "__main__":
    unittest.main()
