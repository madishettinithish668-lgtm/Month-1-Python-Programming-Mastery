"""Unit tests for unit converter module."""

import unittest

from modules.unit_converter import UnitConverter


class TestUnitConverter(unittest.TestCase):
    def setUp(self):
        self.converter = UnitConverter()

    def test_length_meter_to_centimeter(self):
        result = self.converter.convert_by_factor(1, "meter", "centimeter", self.converter.LENGTH_TO_METER)
        self.assertEqual(result, 100)

    def test_weight_kg_to_gram(self):
        result = self.converter.convert_by_factor(2, "kilogram", "gram", self.converter.WEIGHT_TO_KG)
        self.assertEqual(result, 2000)

    def test_time_hour_to_minute(self):
        result = self.converter.convert_by_factor(1, "hour", "minute", self.converter.TIME_TO_SECOND)
        self.assertEqual(result, 60)

    def test_celsius_to_fahrenheit(self):
        result = self.converter.convert_temperature(0, "celsius", "fahrenheit")
        self.assertEqual(result, 32)

    def test_fahrenheit_to_celsius(self):
        result = self.converter.convert_temperature(212, "fahrenheit", "celsius")
        self.assertAlmostEqual(result, 100)


if __name__ == "__main__":
    unittest.main()
