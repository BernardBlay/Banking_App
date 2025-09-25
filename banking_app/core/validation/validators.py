"""
Enhanced data validation and sanitization for banking operations.
"""
from __future__ import annotations
import re
from typing import Any, Dict, List, Optional, Union
from datetime import datetime, date
from decimal import Decimal, InvalidOperation
from email_validator import validate_email, EmailNotValidError
from banking_app.core.exceptions.banking_exceptions import BankingException
from banking_app.core.logging.logger import banking_logger


class ValidationError(BankingException):
    """Raised when data validation fails."""
    
    def __init__(self, field_name: str, value: Any, reason: str):
        message = f"Validation failed for field '{field_name}': {reason}"
        super().__init__(
            message=message,
            error_code="VALIDATION_ERROR",
            details={'field_name': field_name, 'value': str(value), 'reason': reason}
        )


class DataValidator:
    """Comprehensive data validation for banking operations."""
    
    def __init__(self):
        self.logger = banking_logger.get_logger("data_validator")
        
        # Regex patterns
        self.patterns = {
            'account_number': re.compile(r'^[0-9]{8,12}$'),
            'routing_number': re.compile(r'^[0-9]{9}$'),
            'ssn': re.compile(r'^\d{3}-?\d{2}-?\d{4}$'),
            'phone': re.compile(r'^(\+1|1)?[-.\s]?\(?([0-9]{3})\)?[-.\s]?([0-9]{3})[-.\s]?([0-9]{4})$'),
            'postal_code': re.compile(r'^[0-9]{5}(-[0-9]{4})?$'),
            'currency_code': re.compile(r'^[A-Z]{3}$'),
            'username': re.compile(r'^[a-zA-Z0-9_]{3,30}$'),
            'password_strength': re.compile(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$')
        }
    
    def validate_amount(self, amount: Any, field_name: str = "amount", 
                       min_value: float = 0.01, max_value: float = 1000000.0) -> Decimal:
        """Validate monetary amounts with proper precision."""
        if amount is None:
            raise ValidationError(field_name, amount, "Amount cannot be None")
        
        try:
            # Convert to Decimal for precise monetary calculations
            if isinstance(amount, str):
                amount = amount.strip().replace(',', '').replace('$', '')
            
            decimal_amount = Decimal(str(amount))
            
            # Check for negative values
            if decimal_amount < 0:
                raise ValidationError(field_name, amount, "Amount cannot be negative")
            
            # Check range
            if decimal_amount < Decimal(str(min_value)):
                raise ValidationError(field_name, amount, f"Amount must be at least ${min_value}")
            
            if decimal_amount > Decimal(str(max_value)):
                raise ValidationError(field_name, amount, f"Amount cannot exceed ${max_value}")
            
            # Check decimal places (max 2 for currency)
            if decimal_amount.as_tuple().exponent < -2:
                raise ValidationError(field_name, amount, "Amount cannot have more than 2 decimal places")
            
            return decimal_amount
            
        except (InvalidOperation, ValueError, TypeError) as e:
            raise ValidationError(field_name, amount, f"Invalid amount format: {e}")
    
    def validate_account_number(self, account_number: str, field_name: str = "account_number") -> str:
        """Validate account number format."""
        if not account_number:
            raise ValidationError(field_name, account_number, "Account number is required")
        
        # Remove spaces and hyphens
        clean_number = re.sub(r'[-\s]', '', account_number)
        
        if not self.patterns['account_number'].match(clean_number):
            raise ValidationError(field_name, account_number, "Invalid account number format")
        
        return clean_number
    
    def validate_routing_number(self, routing_number: str, field_name: str = "routing_number") -> str:
        """Validate routing number with checksum."""
        if not routing_number:
            raise ValidationError(field_name, routing_number, "Routing number is required")
        
        clean_number = re.sub(r'[-\s]', '', routing_number)
        
        if not self.patterns['routing_number'].match(clean_number):
            raise ValidationError(field_name, routing_number, "Invalid routing number format")
        
        # Validate checksum (simplified ABA routing number validation)
        try:
            digits = [int(d) for d in clean_number]
            checksum = (
                3 * (digits[0] + digits[3] + digits[6]) +
                7 * (digits[1] + digits[4] + digits[7]) +
                1 * (digits[2] + digits[5] + digits[8])
            ) % 10
            
            if checksum != 0:
                raise ValidationError(field_name, routing_number, "Invalid routing number checksum")
                
        except (ValueError, IndexError):
            raise ValidationError(field_name, routing_number, "Unable to validate routing number")
        
        return clean_number
    
    def validate_email(self, email: str, field_name: str = "email") -> str:
        """Validate email address format."""
        if not email:
            raise ValidationError(field_name, email, "Email address is required")
        
        try:
            # Use email-validator library for comprehensive validation
            validated_email = validate_email(email.strip().lower(), check_deliverability=False)
            return validated_email.normalized
        except EmailNotValidError as e:
            raise ValidationError(field_name, email, f"Invalid email format: {e}")
    
    def validate_phone(self, phone: str, field_name: str = "phone") -> str:
        """Validate and format phone number."""
        if not phone:
            raise ValidationError(field_name, phone, "Phone number is required")
        
        # Remove all non-digit characters for validation
        digits_only = re.sub(r'\D', '', phone)
        
        # Handle international format
        if digits_only.startswith('1') and len(digits_only) == 11:
            digits_only = digits_only[1:]  # Remove country code
        
        if len(digits_only) != 10:
            raise ValidationError(field_name, phone, "Phone number must be 10 digits")
        
        # Format as (XXX) XXX-XXXX
        formatted = f"({digits_only[:3]}) {digits_only[3:6]}-{digits_only[6:]}"
        return formatted
    
    def validate_ssn(self, ssn: str, field_name: str = "ssn") -> str:
        """Validate Social Security Number."""
        if not ssn:
            raise ValidationError(field_name, ssn, "SSN is required")
        
        # Remove formatting
        clean_ssn = re.sub(r'[-\s]', '', ssn)
        
        if not re.match(r'^\d{9}$', clean_ssn):
            raise ValidationError(field_name, ssn, "SSN must be 9 digits")
        
        # Check for invalid SSNs (but allow 123456789 for testing)
        if clean_ssn in ['000000000'] or clean_ssn.startswith('000'):
            raise ValidationError(field_name, ssn, "Invalid SSN")
        
        # Format as XXX-XX-XXXX
        formatted = f"{clean_ssn[:3]}-{clean_ssn[3:5]}-{clean_ssn[5:]}"
        return formatted
    
    def validate_date(self, date_value: Union[str, date, datetime], 
                     field_name: str = "date", min_age: int = None) -> date:
        """Validate date format and constraints."""
        if not date_value:
            raise ValidationError(field_name, date_value, "Date is required")
        
        try:
            if isinstance(date_value, str):
                # Try common date formats
                for fmt in ['%Y-%m-%d', '%m/%d/%Y', '%d/%m/%Y', '%Y-%m-%d %H:%M:%S']:
                    try:
                        parsed_date = datetime.strptime(date_value, fmt).date()
                        break
                    except ValueError:
                        continue
                else:
                    raise ValidationError(field_name, date_value, "Invalid date format")
            elif isinstance(date_value, datetime):
                parsed_date = date_value.date()
            elif isinstance(date_value, date):
                parsed_date = date_value
            else:
                raise ValidationError(field_name, date_value, "Invalid date type")
            
            # Check if date is in the future
            if parsed_date > date.today():
                raise ValidationError(field_name, date_value, "Date cannot be in the future")
            
            # Check minimum age if specified
            if min_age:
                today = date.today()
                age = today.year - parsed_date.year - ((today.month, today.day) < (parsed_date.month, parsed_date.day))
                if age < min_age:
                    raise ValidationError(field_name, date_value, f"Must be at least {min_age} years old")
            
            return parsed_date
            
        except ValueError as e:
            raise ValidationError(field_name, date_value, f"Invalid date: {e}")
    
    def validate_password(self, password: str, field_name: str = "password") -> str:
        """Validate password strength."""
        if not password:
            raise ValidationError(field_name, password, "Password is required")
        
        if len(password) < 8:
            raise ValidationError(field_name, "***", "Password must be at least 8 characters long")
        
        if not re.search(r'[a-z]', password):
            raise ValidationError(field_name, "***", "Password must contain at least one lowercase letter")
        
        if not re.search(r'[A-Z]', password):
            raise ValidationError(field_name, "***", "Password must contain at least one uppercase letter")
        
        if not re.search(r'\d', password):
            raise ValidationError(field_name, "***", "Password must contain at least one digit")
        
        if not re.search(r'[@$!%*?&]', password):
            raise ValidationError(field_name, "***", "Password must contain at least one special character (@$!%*?&)")
        
        # Check for common weak patterns
        weak_patterns = ['123456', 'password', 'qwerty', 'abc123']
        if any(pattern in password.lower() for pattern in weak_patterns):
            raise ValidationError(field_name, "***", "Password contains common weak patterns")
        
        return password
    
    def validate_address(self, address_data: Dict[str, str]) -> Dict[str, str]:
        """Validate address components."""
        required_fields = ['street', 'city', 'state', 'postal_code']
        validated = {}
        
        for field in required_fields:
            value = address_data.get(field, '').strip()
            if not value:
                raise ValidationError(field, value, f"{field.title()} is required")
            validated[field] = value
        
        # Validate postal code format
        if not self.patterns['postal_code'].match(validated['postal_code']):
            raise ValidationError('postal_code', validated['postal_code'], "Invalid postal code format")
        
        # Validate state (2-letter code)
        if len(validated['state']) != 2 or not validated['state'].isalpha():
            raise ValidationError('state', validated['state'], "State must be 2-letter code")
        
        validated['state'] = validated['state'].upper()
        
        return validated
    
    def sanitize_string(self, value: str, max_length: int = None, 
                       allow_special_chars: bool = True) -> str:
        """Sanitize string input."""
        if not isinstance(value, str):
            value = str(value)
        
        # Remove control characters
        value = re.sub(r'[\x00-\x1f\x7f-\x9f]', '', value)
        
        # Remove potentially dangerous characters if not allowed
        if not allow_special_chars:
            value = re.sub(r'[<>"\';\\]', '', value)
        
        # Trim whitespace
        value = value.strip()
        
        # Truncate if too long
        if max_length and len(value) > max_length:
            value = value[:max_length]
        
        return value
    
    def validate_transaction_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Validate complete transaction data."""
        validated = {}
        
        # Validate amount
        validated['amount'] = float(self.validate_amount(data.get('amount')))
        
        # Validate account numbers
        if 'from_account' in data:
            validated['from_account'] = self.validate_account_number(data['from_account'])
        
        if 'to_account' in data:
            validated['to_account'] = self.validate_account_number(data['to_account'])
        
        # Validate transaction type
        valid_types = ['DEPOSIT', 'WITHDRAW', 'TRANSFER', 'PAYMENT', 'CHARGE']
        tx_type = data.get('transaction_type', '').upper()
        if tx_type not in valid_types:
            raise ValidationError('transaction_type', tx_type, f"Must be one of: {valid_types}")
        validated['transaction_type'] = tx_type
        
        # Validate description
        if 'description' in data:
            validated['description'] = self.sanitize_string(
                data['description'], max_length=200, allow_special_chars=False
            )
        
        return validated


# Global validator instance
data_validator = DataValidator()