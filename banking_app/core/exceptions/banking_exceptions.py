from __future__ import annotations
from typing import Optional, Dict, Any


class BankingException(Exception):
    """Base exception for all banking-related errors."""
    
    def __init__(self, message: str, error_code: str = None, details: Dict[str, Any] = None):
        super().__init__(message)
        self.message = message
        self.error_code = error_code or "BANKING_ERROR"
        self.details = details or {}
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'error_type': self.__class__.__name__,
            'message': self.message,
            'error_code': self.error_code,
            'details': self.details
        }


class InsufficientFundsError(BankingException):
    """Raised when account has insufficient funds for transaction."""
    
    def __init__(self, account_number: str, requested_amount: float, available_balance: float):
        message = f"Insufficient funds in account {account_number}. Requested: ${requested_amount:.2f}, Available: ${available_balance:.2f}"
        super().__init__(
            message=message,
            error_code="INSUFFICIENT_FUNDS",
            details={
                'account_number': account_number,
                'requested_amount': requested_amount,
                'available_balance': available_balance
            }
        )


class InvalidAmountError(BankingException):
    """Raised when transaction amount is invalid."""
    
    def __init__(self, amount: float, reason: str = "Amount must be positive"):
        message = f"Invalid amount: ${amount:.2f}. {reason}"
        super().__init__(
            message=message,
            error_code="INVALID_AMOUNT",
            details={'amount': amount, 'reason': reason}
        )


class AccountNotFoundError(BankingException):
    """Raised when account is not found."""
    
    def __init__(self, account_number: str):
        message = f"Account not found: {account_number}"
        super().__init__(
            message=message,
            error_code="ACCOUNT_NOT_FOUND",
            details={'account_number': account_number}
        )


class UserNotFoundError(BankingException):
    """Raised when user is not found."""
    
    def __init__(self, identifier: str, identifier_type: str = "username"):
        message = f"User not found with {identifier_type}: {identifier}"
        super().__init__(
            message=message,
            error_code="USER_NOT_FOUND",
            details={'identifier': identifier, 'identifier_type': identifier_type}
        )


class AuthenticationError(BankingException):
    """Raised when authentication fails."""
    
    def __init__(self, reason: str = "Invalid credentials"):
        message = f"Authentication failed: {reason}"
        super().__init__(
            message=message,
            error_code="AUTHENTICATION_ERROR",
            details={'reason': reason}
        )


class FraudDetectionError(BankingException):
    """Raised when fraud is detected."""
    
    def __init__(self, account_number: str, transaction_type: str, amount: float, reason: str):
        message = f"Fraud detected for account {account_number}: {reason}"
        super().__init__(
            message=message,
            error_code="FRAUD_DETECTED",
            details={
                'account_number': account_number,
                'transaction_type': transaction_type,
                'amount': amount,
                'reason': reason
            }
        )


class TransactionError(BankingException):
    """Raised when transaction processing fails."""
    
    def __init__(self, transaction_type: str, account_number: str, reason: str):
        message = f"Transaction failed: {transaction_type} for account {account_number}. {reason}"
        super().__init__(
            message=message,
            error_code="TRANSACTION_ERROR",
            details={
                'transaction_type': transaction_type,
                'account_number': account_number,
                'reason': reason
            }
        )


class SecurityError(BankingException):
    """Raised when security check fails."""
    
    def __init__(self, security_check: str, reason: str):
        message = f"Security check failed: {security_check}. {reason}"
        super().__init__(
            message=message,
            error_code="SECURITY_ERROR",
            details={'security_check': security_check, 'reason': reason}
        )


class DatabaseError(BankingException):
    """Raised when database operation fails."""
    
    def __init__(self, operation: str, reason: str):
        message = f"Database operation failed: {operation}. {reason}"
        super().__init__(
            message=message,
            error_code="DATABASE_ERROR",
            details={'operation': operation, 'reason': reason}
        )
