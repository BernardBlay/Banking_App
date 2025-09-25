from .base import Account
from banking_app.core.exceptions.banking_exceptions import (
    InvalidAmountError, InsufficientFundsError, TransactionError
)
from banking_app.core.config.settings import config


class SavingsAccount(Account):
    def __init__(self, account_number: str, owner: str, balance: float = 0.0, status: str = 'ACTIVE'):
        super().__init__(account_number, owner, balance, status)
        # Load configuration
        savings_config = config.get_account_config("savings")
        self.INTEREST_RATE = savings_config.get("interest_rate", 0.02)
        self.MINIMUM_BALANCE = savings_config.get("minimum_balance", 100.0)
        self.MONTHLY_FEE = savings_config.get("monthly_fee", 0.0)
        self.WITHDRAWAL_LIMIT = 6
        self._withdrawals_this_month = 0

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise InvalidAmountError(amount, "Amount must be positive")
        
        try:
            self._fraud_check(amount)
            self._balance += amount
            self._add_tx('DEPOSIT', amount)
        except Exception as e:
            raise TransactionError("DEPOSIT", self._account_number, str(e))

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise InvalidAmountError(amount, "Amount must be positive")
        
        if self._withdrawals_this_month >= self.WITHDRAWAL_LIMIT:
            raise TransactionError(
                "WITHDRAW", 
                self._account_number, 
                f"Monthly withdrawal limit of {self.WITHDRAWAL_LIMIT} transactions reached"
            )
        
        if amount > self._balance:
            raise InsufficientFundsError(
                account_number=self._account_number,
                requested_amount=amount,
                available_balance=self._balance
            )
        
        # Check minimum balance requirement
        if (self._balance - amount) < self.MINIMUM_BALANCE:
            raise TransactionError(
                "WITHDRAW",
                self._account_number,
                f"Transaction would violate minimum balance requirement of ${self.MINIMUM_BALANCE:.2f}"
            )
        
        try:
            self._fraud_check(amount)
            self._balance -= amount
            self._withdrawals_this_month += 1
            self._add_tx('WITHDRAW', amount)
        except Exception as e:
            raise TransactionError("WITHDRAW", self._account_number, str(e))

    def calculate_interest(self) -> float:
        return self._balance * self.INTEREST_RATE / 12
