import unittest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from banking_app.core.accounts.checking import CheckingAccount
from banking_app.core.accounts.savings import SavingsAccount
from banking_app.core.exceptions.banking_exceptions import (
    InvalidAmountError, InsufficientFundsError, FraudDetectionError
)


class TestCheckingAccount(unittest.TestCase):
    def setUp(self):
        self.account = CheckingAccount("CHK001", "Test User", 1000.0)
    
    def test_deposit_positive_amount(self):
        """Test depositing a positive amount."""
        self.account.deposit(100.0)
        self.assertEqual(self.account.balance, 1100.0)
    
    def test_deposit_negative_amount(self):
        """Test depositing a negative amount raises error."""
        with self.assertRaises(InvalidAmountError):
            self.account.deposit(-100.0)
    
    def test_deposit_zero_amount(self):
        """Test depositing zero amount raises error."""
        with self.assertRaises(InvalidAmountError):
            self.account.deposit(0.0)
    
    def test_withdraw_within_balance(self):
        """Test withdrawing within available balance."""
        self.account.withdraw(100.0)
        self.assertEqual(self.account.balance, 900.0)
    
    def test_withdraw_with_overdraft(self):
        """Test withdrawing with overdraft protection."""
        self.account.withdraw(1050.0)  # Should allow with overdraft
        self.assertEqual(self.account.balance, -50.0 - self.account.OVERDRAFT_FEE)
    
    def test_withdraw_exceeds_overdraft_limit(self):
        """Test withdrawing beyond overdraft limit raises error."""
        with self.assertRaises(InsufficientFundsError):
            self.account.withdraw(1200.0)  # Exceeds overdraft limit
    
    def test_fraud_detection_large_amount(self):
        """Test fraud detection for large amounts."""
        from banking_app.core.exceptions.banking_exceptions import TransactionError
        with self.assertRaises(TransactionError):
            self.account.deposit(15000.0)  # Exceeds fraud limit
    
    def test_transaction_history(self):
        """Test transaction history recording."""
        initial_count = len(self.account.transaction_history)
        self.account.deposit(100.0)
        self.assertEqual(len(self.account.transaction_history), initial_count + 1)
        
        transaction = self.account.transaction_history[-1]
        self.assertEqual(transaction['type'], 'DEPOSIT')
        self.assertEqual(transaction['amount'], 100.0)


class TestSavingsAccount(unittest.TestCase):
    def setUp(self):
        self.account = SavingsAccount("SAV001", "Test User", 1000.0)
    
    def test_interest_calculation(self):
        """Test interest calculation."""
        interest = self.account.calculate_interest()
        self.assertGreater(interest, 0)
        # Interest is calculated monthly (annual rate / 12)
        expected_interest = 1000.0 * self.account.INTEREST_RATE / 12
        self.assertEqual(interest, expected_interest)
    
    def test_minimum_balance_requirement(self):
        """Test minimum balance requirement."""
        # The enhanced savings account now properly handles insufficient funds
        with self.assertRaises(InsufficientFundsError):  # Enhanced error handling
            self.account.withdraw(1100.0)  # Would exceed available balance


if __name__ == '__main__':
    unittest.main()
