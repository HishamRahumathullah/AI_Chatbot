import unittest
from unittest.mock import patch
from main import get_bitcoin_price

class TestCryptoAnalyse(unittest.TestCase):
    @patch('requests.get')
    def test_get_bitcoin_price_success(self, mock_get):
        # Mock successful API response
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = {'bitcoin': {'usd': 50000}}

        # We check if it runs without error (it prints the price)
        try:
            get_bitcoin_price()
        except Exception as e:
            self.fail(f"get_bitcoin_price raised {e} unexpectedly!")

    @patch('requests.get')
    def test_get_bitcoin_price_failure(self, mock_get):
        # Mock failed API response
        mock_get.return_value.status_code = 404
        mock_get.side_effect = Exception("API error")

        # It should handle the exception and print an error message
        get_bitcoin_price()

if __name__ == '__main__':
    unittest.main()
