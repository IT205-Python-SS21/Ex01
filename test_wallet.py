import unittest
from momo_wallet import Wallet, InvalidAmountError, InsufficientBalanceError

class TestWallet(unittest.TestCase):
    """Unit tests for the Wallet class."""

    def setUp(self):
        """Initialize a new Wallet instance before each test."""
        self.wallet = Wallet()

    def test_deposit_success(self):
        """Test if a valid deposit increases the balance correctly."""
        initial_balance = self.wallet.balance
        self.wallet.deposit(500000)
        self.assertEqual(self.wallet.balance, initial_balance + 500000)

    def test_transfer_insufficient_balance(self):
        """Test if transfer raises InsufficientBalanceError."""
        self.wallet.deposit(300000)
        # Bắt buộc phải có exception khi số dư không đủ
        with self.assertRaises(InsufficientBalanceError):
            self.wallet.transfer("0987654321", 500000)

    def test_invalid_amount(self):
        """Test if deposit/transfer raises InvalidAmountError for <0."""
        with self.assertRaises(InvalidAmountError):
            self.wallet.deposit(-100000)
            
        self.wallet.deposit(100000)
        with self.assertRaises(InvalidAmountError):
            self.wallet.transfer("0987654321", -50000)

if __name__ == "__main__":
    unittest.main()