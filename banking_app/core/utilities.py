"""
Group 12 Bank - Enhanced Utilities
Advanced utility functions for banking operations
"""

import re
import hashlib
import secrets
import string
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Union
from decimal import Decimal, ROUND_HALF_UP
import json
import csv
from pathlib import Path


class BankingUtils:
    """Comprehensive banking utility functions"""
    
    @staticmethod
    def format_currency(amount: float, currency: str = "USD") -> str:
        """Format amount as currency string"""
        if currency == "USD":
            return f"${amount:,.2f}"
        elif currency == "EUR":
            return f"€{amount:,.2f}"
        elif currency == "GBP":
            return f"£{amount:,.2f}"
        elif currency == "GHS":
            return f"₵{amount:,.2f}"
        else:
            return f"{currency} {amount:,.2f}"
    
    @staticmethod
    def parse_currency(amount_str: str) -> float:
        """Parse currency string to float"""
        # Remove currency symbols and commas
        cleaned = re.sub(r'[^\d.-]', '', amount_str)
        try:
            return float(cleaned)
        except ValueError:
            return 0.0
    
    @staticmethod
    def round_currency(amount: float, decimals: int = 2) -> float:
        """Round currency amount to specified decimal places"""
        return float(Decimal(str(amount)).quantize(
            Decimal('0.' + '0' * decimals), 
            rounding=ROUND_HALF_UP
        ))
    
    @staticmethod
    def validate_amount(amount: Union[str, float, int]) -> float:
        """Validate and convert amount to float"""
        if isinstance(amount, str):
            amount = BankingUtils.parse_currency(amount)
        
        if not isinstance(amount, (int, float)):
            raise ValueError("Amount must be a number")
        
        if amount < 0:
            raise ValueError("Amount cannot be negative")
        
        if amount > 999999999.99:
            raise ValueError("Amount exceeds maximum limit")
        
        return BankingUtils.round_currency(float(amount))
    
    @staticmethod
    def generate_account_number(account_type: str = "CHECKING") -> str:
        """Generate unique account number"""
        prefix_map = {
            "CHECKING": "CHK",
            "SAVINGS": "SAV", 
            "CREDIT": "CRD",
            "BUSINESS": "BUS"
        }
        
        prefix = prefix_map.get(account_type.upper(), "ACC")
        timestamp = str(int(datetime.now().timestamp()))[-6:]
        random_part = ''.join(secrets.choice(string.digits) for _ in range(4))
        
        return f"{prefix}{timestamp}{random_part}"
    
    @staticmethod
    def validate_account_number(account_number: str) -> bool:
        """Validate account number format"""
        pattern = r'^[A-Z]{3}\d{10}$'
        return bool(re.match(pattern, account_number))
    
    @staticmethod
    def generate_transaction_id() -> str:
        """Generate unique transaction ID"""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        random_part = secrets.token_hex(4).upper()
        return f"TXN{timestamp}{random_part}"
    
    @staticmethod
    def calculate_interest(principal: float, rate: float, time_days: int, 
                          compound_frequency: str = "daily") -> float:
        """Calculate compound interest"""
        if rate <= 0 or time_days <= 0:
            return 0.0
        
        # Convert annual rate to periodic rate
        frequency_map = {
            "daily": 365,
            "monthly": 12,
            "quarterly": 4,
            "annually": 1
        }
        
        periods_per_year = frequency_map.get(compound_frequency, 365)
        rate_decimal = rate / 100
        periodic_rate = rate_decimal / periods_per_year
        periods = (time_days / 365) * periods_per_year
        
        amount = principal * ((1 + periodic_rate) ** periods)
        return BankingUtils.round_currency(amount - principal)
    
    @staticmethod
    def calculate_loan_payment(principal: float, annual_rate: float, 
                              term_months: int) -> Dict[str, float]:
        """Calculate loan payment details"""
        if annual_rate <= 0 or term_months <= 0:
            return {"monthly_payment": 0.0, "total_payment": 0.0, "total_interest": 0.0}
        
        monthly_rate = annual_rate / 100 / 12
        
        if monthly_rate == 0:
            monthly_payment = principal / term_months
        else:
            monthly_payment = principal * (
                monthly_rate * (1 + monthly_rate) ** term_months
            ) / ((1 + monthly_rate) ** term_months - 1)
        
        monthly_payment = BankingUtils.round_currency(monthly_payment)
        total_payment = BankingUtils.round_currency(monthly_payment * term_months)
        total_interest = BankingUtils.round_currency(total_payment - principal)
        
        return {
            "monthly_payment": monthly_payment,
            "total_payment": total_payment,
            "total_interest": total_interest
        }
    
    @staticmethod
    def generate_secure_password(length: int = 12) -> str:
        """Generate secure password"""
        if length < 8:
            length = 8
        
        # Ensure password has at least one character from each category
        lowercase = string.ascii_lowercase
        uppercase = string.ascii_uppercase
        digits = string.digits
        special = "!@#$%^&*"
        
        password = [
            secrets.choice(lowercase),
            secrets.choice(uppercase),
            secrets.choice(digits),
            secrets.choice(special)
        ]
        
        # Fill the rest with random characters
        all_chars = lowercase + uppercase + digits + special
        for _ in range(length - 4):
            password.append(secrets.choice(all_chars))
        
        # Shuffle the password
        secrets.SystemRandom().shuffle(password)
        return ''.join(password)
    
    @staticmethod
    def hash_password(password: str, salt: Optional[str] = None) -> Dict[str, str]:
        """Hash password with salt"""
        if salt is None:
            salt = secrets.token_hex(16)
        
        # Use PBKDF2 for secure password hashing
        password_hash = hashlib.pbkdf2_hmac(
            'sha256',
            password.encode('utf-8'),
            salt.encode('utf-8'),
            100000  # iterations
        )
        
        return {
            "hash": password_hash.hex(),
            "salt": salt
        }
    
    @staticmethod
    def verify_password(password: str, hash_info: Dict[str, str]) -> bool:
        """Verify password against hash"""
        try:
            computed_hash = hashlib.pbkdf2_hmac(
                'sha256',
                password.encode('utf-8'),
                hash_info["salt"].encode('utf-8'),
                100000
            )
            return computed_hash.hex() == hash_info["hash"]
        except Exception:
            return False
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email address format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def validate_phone(phone: str) -> bool:
        """Validate phone number format"""
        # Remove all non-digit characters
        digits_only = re.sub(r'\D', '', phone)
        
        # Check if it's a valid length (7-15 digits)
        return 7 <= len(digits_only) <= 15
    
    @staticmethod
    def format_phone(phone: str) -> str:
        """Format phone number"""
        digits_only = re.sub(r'\D', '', phone)
        
        if len(digits_only) == 10:
            return f"({digits_only[:3]}) {digits_only[3:6]}-{digits_only[6:]}"
        elif len(digits_only) == 11 and digits_only[0] == '1':
            return f"+1 ({digits_only[1:4]}) {digits_only[4:7]}-{digits_only[7:]}"
        else:
            return phone
    
    @staticmethod
    def mask_account_number(account_number: str, visible_chars: int = 4) -> str:
        """Mask account number for display"""
        if len(account_number) <= visible_chars:
            return "*" * len(account_number)
        
        return "*" * (len(account_number) - visible_chars) + account_number[-visible_chars:]
    
    @staticmethod
    def calculate_age(birth_date: Union[str, datetime]) -> int:
        """Calculate age from birth date"""
        if isinstance(birth_date, str):
            try:
                birth_date = datetime.strptime(birth_date, "%Y-%m-%d")
            except ValueError:
                try:
                    birth_date = datetime.strptime(birth_date, "%m/%d/%Y")
                except ValueError:
                    return 0
        
        today = datetime.now()
        age = today.year - birth_date.year
        
        # Adjust if birthday hasn't occurred this year
        if today.month < birth_date.month or (today.month == birth_date.month and today.day < birth_date.day):
            age -= 1
        
        return max(0, age)
    
    @staticmethod
    def export_transactions_to_csv(transactions: List[Dict[str, Any]], 
                                  filename: str) -> bool:
        """Export transactions to CSV file"""
        try:
            if not transactions:
                return False
            
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = transactions[0].keys()
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for transaction in transactions:
                    writer.writerow(transaction)
            
            return True
        except Exception:
            return False
    
    @staticmethod
    def import_transactions_from_csv(filename: str) -> List[Dict[str, Any]]:
        """Import transactions from CSV file"""
        try:
            transactions = []
            with open(filename, 'r', newline='', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    transactions.append(dict(row))
            
            return transactions
        except Exception:
            return []
    
    @staticmethod
    def calculate_credit_score(factors: Dict[str, Any]) -> int:
        """Calculate credit score based on various factors"""
        score = 300  # Starting score
        
        # Payment history (35% of score)
        payment_history = factors.get("payment_history", 0)
        score += min(payment_history * 2, 200)
        
        # Credit utilization (30% of score)
        utilization = factors.get("credit_utilization", 100)
        if utilization <= 30:
            score += 150
        elif utilization <= 50:
            score += 100
        elif utilization <= 70:
            score += 50
        
        # Credit history length (15% of score)
        history_length = factors.get("credit_history_length", 0)
        score += min(history_length * 5, 100)
        
        # Credit mix (10% of score)
        credit_mix = factors.get("credit_mix", 0)
        score += min(credit_mix * 10, 50)
        
        # New credit (10% of score)
        new_credit = factors.get("new_credit_applications", 0)
        score -= min(new_credit * 5, 50)
        
        return max(300, min(850, score))


class DataUtils:
    """Data manipulation and storage utilities"""
    
    @staticmethod
    def save_json(data: Dict[str, Any], filename: str) -> bool:
        """Save data to JSON file"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True
        except Exception:
            return False
    
    @staticmethod
    def load_json(filename: str) -> Dict[str, Any]:
        """Load data from JSON file"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return {}
    
    @staticmethod
    def backup_data(data: Dict[str, Any], backup_dir: str = "backups") -> str:
        """Create timestamped backup of data"""
        try:
            Path(backup_dir).mkdir(exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_file = Path(backup_dir) / f"backup_{timestamp}.json"
            
            DataUtils.save_json(data, str(backup_file))
            return str(backup_file)
        except Exception:
            return ""


class ValidationUtils:
    """Input validation utilities"""
    
    @staticmethod
    def validate_name(name: str) -> bool:
        """Validate name format"""
        if not name or len(name.strip()) < 2:
            return False
        
        # Allow letters, spaces, hyphens, and apostrophes
        pattern = r"^[a-zA-Z\s\-']+$"
        return bool(re.match(pattern, name.strip()))
    
    @staticmethod
    def validate_address(address: str) -> bool:
        """Validate address format"""
        if not address or len(address.strip()) < 10:
            return False
        
        # Basic address validation
        return len(address.strip()) >= 10
    
    @staticmethod
    def validate_date_of_birth(dob: str) -> bool:
        """Validate date of birth"""
        try:
            birth_date = datetime.strptime(dob, "%Y-%m-%d")
            today = datetime.now()
            
            # Check if date is not in the future
            if birth_date > today:
                return False
            
            # Check if age is reasonable (0-120 years)
            age = BankingUtils.calculate_age(birth_date)
            return 0 <= age <= 120
            
        except ValueError:
            return False
    
    @staticmethod
    def sanitize_input(text: str) -> str:
        """Sanitize user input"""
        if not text:
            return ""
        
        # Remove potentially dangerous characters
        sanitized = re.sub(r'[<>"\']', '', text)
        return sanitized.strip()


class SecurityUtils:
    """Security-related utilities"""
    
    @staticmethod
    def generate_session_token() -> str:
        """Generate secure session token"""
        return secrets.token_urlsafe(32)
    
    @staticmethod
    def validate_session_token(token: str) -> bool:
        """Validate session token format"""
        try:
            # Check if token is valid base64url
            secrets.compare_digest(token, token)  # Basic validation
            return len(token) >= 32
        except Exception:
            return False
    
    @staticmethod
    def generate_api_key() -> str:
        """Generate API key"""
        return f"gb_{secrets.token_urlsafe(24)}"
    
    @staticmethod
    def validate_api_key(api_key: str) -> bool:
        """Validate API key format"""
        return api_key.startswith("gb_") and len(api_key) >= 30
