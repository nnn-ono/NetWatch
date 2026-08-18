import unittest
from src.ip_analyzer import analyze_ip


class TestIPAnalyzer(unittest.TestCase):

    def test_valid_ip(self):
        result = analyze_ip("192.168.1.50/24")

        self.assertEqual(result["network"], "192.168.1.0")
        self.assertEqual(result["broadcast"], "192.168.1.255")
        self.assertEqual(result["netmask"], "255.255.255.0")

    def test_different_subnet(self):
        result = analyze_ip("10.0.0.15/16")

        self.assertEqual(result["network"], "10.0.0.0")
        self.assertEqual(result["broadcast"], "10.0.255.255")

    def test_invalid_ip(self):
        with self.assertRaises(ValueError):
            analyze_ip("999.999.999.999/24")


if __name__ == "__main__":
    unittest.main()
