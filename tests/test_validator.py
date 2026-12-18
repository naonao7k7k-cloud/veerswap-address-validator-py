import unittest
from veerswap_address_validator import (
    requires_memo,
    validate_address,
    validate_memo,
    validate_transfer,
)


class TestVeerSwapAddressValidator(unittest.TestCase):
    def test_valid_addresses(self):
        self.assertTrue(validate_address("0x742d35Cc6634C0532925a3b844Bc454e4438f44e", "ETH"))
        self.assertTrue(validate_address("bc1qw508d6qejxtdg4y5r3zarvary0c5xw7kv8f3t4", "BTC"))
        self.assertTrue(validate_address("TNPeeaaFB7K9cmo4uQpcU32zGK8G1NYqeL", "TRX"))
        self.assertTrue(validate_address("rEb8TK3gBgk5auZkwc6sHnwrGVJH8DuaLh", "XRP"))

    def test_invalid_addresses(self):
        self.assertFalse(validate_address("0x123", "ETH"))
        self.assertFalse(validate_address("TNPeeaaFB7K9cmo4uQpcU32zGK8G1NYqeL", "ETH"))

    def test_memo_checks(self):
        self.assertTrue(requires_memo("XRP"))
        self.assertTrue(requires_memo("TON"))
        self.assertFalse(requires_memo("BTC"))
        self.assertTrue(validate_memo("123456", "XRP"))
        self.assertFalse(validate_memo("abc", "XRP"))

    def test_transfer(self):
        res = validate_transfer("XRP", "rEb8TK3gBgk5auZkwc6sHnwrGVJH8DuaLh", "104829102", True)
        self.assertTrue(res["valid"])


if __name__ == "__main__":
    unittest.main()
