import unittest
from unittest.mock import patch
import ex3

class TestTotal(unittest.TestCase):
    def test_calculate_total(self):
        with patch("ex3.read") as mock_read:
            mock_read.return_value = [10.0, 20.0, 30.0]

            result = ex3.calculate_total("test.txt")
            self.assertEqual(result, 60.0)

if __name__ == '__main__':
    unittest.main()