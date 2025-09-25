"""
Comprehensive test suite for validation functionality.
"""
import unittest
import sys
import os
from decimal import Decimal
from datetime import date, datetime, timedelta

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from banking_app.core.validation.validators import DataValidator, ValidationError


class TestDataValidator(unittest.TestCase):
    
    def setUp(self):
        self.validator = DataValidator()
    
    def test_validate_amount_valid(self):
        """Test valid amount validation."""
        # Test various valid formats
        self.assertEqual(self.validator.validate_amount(100.50), Decimal('100.50'))
        self.assertEqual(self.validator.validate_amount("100.50"), Decimal('100.50'))
        self.assertEqual(self.validator.validate_amount("1,234.56"), Decimal('1234.56'))
        self.assertEqual(self.validator.validate_amount("$500.00"), Decimal('500.00'))
    
    def test_validate_amount_invalid(self):
        """Test invalid amount validation."""
        with self.assertRaises(ValidationError):
            self.validator.validate_amount(-100)  # Negative
        
        with self.assertRaises(ValidationError):
            self.validator.validate_amount(0)  # Zero
        
        with self.assertRaises(ValidationError):
            self.validator.validate_amount("invalid")  # Non-numeric
    
    def test_validate_account_number_valid(self):
        """Test valid account number validation."""
        self.assertEqual(self.validator.validate_account_number("12345678"), "12345678")
        self.assertEqual(self.validator.validate_account_number("123456789012"), "123456789012")
        self.assertEqual(self.validator.validate_account_number("1234-5678"), "12345678")
    
    def test_validate_account_number_invalid(self):
        """Test invalid account number validation."""
        with self.assertRaises(ValidationError):
            self.validator.validate_account_number("1234567")  # Too short
        
        with self.assertRaises(ValidationError):
            self.validator.validate_account_number("12345ABC")  # Contains letters
    
    def test_validate_email_valid(self):
        """Test valid email validation."""
        self.assertEqual(self.validator.validate_email("test@example.com"), "test@example.com")
    
    def test_validate_email_invalid(self):
        """Test invalid email validation."""
        with self.assertRaises(ValidationError):
            self.validator.validate_email("invalid-email")
        
        with self.assertRaises(ValidationError):
            self.validator.validate_email("@example.com")
    
    def test_validate_phone_valid(self):
        """Test valid phone number validation."""
        self.assertEqual(self.validator.validate_phone("1234567890"), "(123) 456-7890")
        self.assertEqual(self.validator.validate_phone("(123) 456-7890"), "(123) 456-7890")
        self.assertEqual(self.validator.validate_phone("123-456-7890"), "(123) 456-7890")
    
    def test_validate_phone_invalid(self):
        """Test invalid phone number validation."""
        with self.assertRaises(ValidationError):
            self.validator.validate_phone("123456789")  # Too short
        
        with self.assertRaises(ValidationError):
            self.validator.validate_phone("")  # Empty string
    
    def test_validate_ssn_valid(self):
        """Test valid SSN validation."""
        self.assertEqual(self.validator.validate_ssn("123456789"), "123-45-6789")
        self.assertEqual(self.validator.validate_ssn("123-45-6789"), "123-45-6789")
    
    def test_validate_ssn_invalid(self):
        """Test invalid SSN validation."""
        with self.assertRaises(ValidationError):
            self.validator.validate_ssn("12345678")  # Too short
        
        with self.assertRaises(ValidationError):
            self.validator.validate_ssn("000123456")  # Invalid format
    
    def test_validate_password_valid(self):
        """Test valid password validation."""
        valid_password = "StrongP@ss123"
        self.assertEqual(self.validator.validate_password(valid_password), valid_password)
    
    def test_validate_password_invalid(self):
        """Test invalid password validation."""
        with self.assertRaises(ValidationError):
            self.validator.validate_password("weak")  # Too short
        
        with self.assertRaises(ValidationError):
            self.validator.validate_password("password123")  # No uppercase
    
    def test_validate_address(self):
        """Test address validation."""
        valid_address = {
            'street': '123 Main St',
            'city': 'Anytown',
            'state': 'CA',
            'postal_code': '12345'
        }
        
        result = self.validator.validate_address(valid_address)
        self.assertEqual(result['state'], 'CA')
        self.assertEqual(result['postal_code'], '12345')
    
    def test_sanitize_string(self):
        """Test string sanitization."""
        # Test control character removal
        result = self.validator.sanitize_string("test\x00\x1f\x7fstring")
        self.assertEqual(result, "teststring")
    
    def test_validate_transaction_data(self):
        """Test transaction data validation."""
        valid_data = {
            'amount': 100.50,
            'from_account': '12345678',
            'to_account': '87654321',
            'transaction_type': 'transfer',
            'description': 'Test transfer'
        }
        
        result = self.validator.validate_transaction_data(valid_data)
        self.assertEqual(result['amount'], 100.50)
        self.assertEqual(result['transaction_type'], 'TRANSFER')


if __name__ == '__main__':
    unittest.main()