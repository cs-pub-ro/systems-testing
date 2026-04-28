import datetime
import unittest
from unittest.mock import Mock
from unittest.mock import patch

def is_leap_year():
    today = datetime.datetime.today()
    return today.year % 400 == 0 or (today.year % 4 == 0 and today.year % 100 != 0)

class TestLeapYear(unittest.TestCase):

    @patch('datetime.datetime')
    def test_is_leap_year_true(self, mock_datetime):
        # Configurăm mock-ul să returneze un an bisect (ex: 2024)
        mock_datetime.today.return_value = datetime.datetime(2024, 1, 1)
        
        self.assertTrue(is_leap_year())

if __name__ == '__main__':
    datetime = Mock()
    mock_date_obj = datetime.datetime.today.return_value
    mock_date_obj.year = 2024

    assert is_leap_year()
    
    unittest.main()