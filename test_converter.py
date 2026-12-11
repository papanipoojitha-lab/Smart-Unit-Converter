import unittest
from converter import length_converter, weight_converter, temperature_converter

class TestConverter(unittest.TestCase):

    def test_length(self):
        self.assertEqual(length_converter(1, "km", "m"), 1000)

    def test_weight(self):
        self.assertEqual(weight_converter(1, "kg", "g"), 1000)

    def test_temperature(self):
        self.assertEqual(temperature_converter(0, "C", "F"), 32)

if __name__ == "__main__":
    unittest.main()