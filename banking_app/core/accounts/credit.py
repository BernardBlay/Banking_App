from .base import Account
from banking_app.core.exceptions.banking_exceptions import (
    InvalidAmountError, InsufficientFundsError, TransactionError
)
from banking_app.core.config.settings import config
from datetime import datetime, timedelta


class CreditAccount(Account):
    def __init__(self, account_number: str, owner: str, balance: float = 0.0, status: str = 'ACTIVE'):
        # Credit accounts start with negative balance (debt)
        super().__init__(account_number, owner, balance, status)
        # Load configuration
        credit_config = config.get_account_config("credit")
        self.INTEREST_RATE = credit_config.get("interest_rate", 0.18)
        self.CREDIT_LIMIT = credit_config.get("credit_limit", 5000.0)
        self.MINIMUM_PAYMENT_RATE = credit_config.get("minimum_payment_rate", 0.02)
        self.LATE_FEE = 25.0
        self.OVER_LIMIT_FEE = 35.0
        self._last_statement_date = datetime.now()
        self._minimum_payment_due = 0.0
        self._payment_due_date = datetime.now() + timedelta(days=30)

    @property
    def available_credit(self) -> float:
        """Calculate available credit (limit minus current balance)."""
        return self.CREDIT_LIMIT - abs(self._balance)

    @property
    def credit_utilization(self) -> float:
        """Calculate credit utilization percentage."""
        if self.CREDIT_LIMIT == 0:
            return 0.0
        return (abs(self._balance) / self.CREDIT_LIMIT) * 100

    def deposit(self, amount: float) -> None:
        """Make a payment to the credit account."""
        if amount <= 0:
            raise InvalidAmountError(amount, "Payment amount must be positive")
        
        try:
            self._fraud_check(amount)
            # Payments reduce the balance (debt)
            self._balance -= amount
            # Ensure balance doesn't go below 0 (overpayment protection)
            if self._balance < 0:
                overpayment = abs(self._balance)
                self._balance = 0
                self._add_tx('PAYMENT', amount - overpayment)
                self._add_tx('OVERPAYMENT_REFUND', overpayment)
            else:
                self._add_tx('PAYMENT', amount)
        except Exception as e:
            raise TransactionError("PAYMENT", self._account_number, str(e))

    def withdraw(self, amount: float) -> None:
        """Make a charge/purchase on the credit account."""
        if amount <= 0:
            raise InvalidAmountError(amount, "Charge amount must be positive")
        
        # Check if charge would exceed credit limit
        if (self._balance + amount) > self.CREDIT_LIMIT:
            # Apply over-limit fee
            self._balance += self.OVER_LIMIT_FEE
            self._add_tx('OVER_LIMIT_FEE', self.OVER_LIMIT_FEE)
            raise TransactionError(
                "CHARGE",
                self._account_number,
                f"Transaction would exceed credit limit of ${self.CREDIT_LIMIT:.2f}. Over-limit fee applied."
            )
        
        try:
            self._fraud_check(amount)
            self._balance += amount  # Charges increase the balance (debt)
            self._add_tx('CHARGE', amount)
        except Exception as e:
            raise TransactionError("CHARGE", self._account_number, str(e))

    def calculate_interest(self) -> float:
        """Calculate monthly interest charge."""
        if self._balance <= 0:
            return 0.0
        return self._balance * (self.INTEREST_RATE / 12)

    def calculate_minimum_payment(self) -> float:
        """Calculate minimum payment due."""
        if self._balance <= 0:
            return 0.0
        
        # Minimum payment is typically 2% of balance or $25, whichever is higher
        min_payment = max(self._balance * self.MINIMUM_PAYMENT_RATE, 25.0)
        return min(min_payment, self._balance)  # Can't pay more than the balance

    def apply_monthly_interest(self) -> None:
        """Apply monthly interest charges."""
        if self._balance > 0:
            interest = self.calculate_interest()
            if interest > 0:
                self._balance += interest
                self._add_tx('INTEREST_CHARGE', interest)

    def generate_statement(self) -> dict:
        """Generate monthly statement information."""
        return {
            'account_number': self._account_number,
            'statement_date': datetime.now().isoformat(),
            'previous_balance': self._balance,
            'current_balance': self._balance,
            'credit_limit': self.CREDIT_LIMIT,
            'available_credit': self.available_credit,
            'minimum_payment_due': self.calculate_minimum_payment(),
            'payment_due_date': self._payment_due_date.isoformat(),
            'credit_utilization': f"{self.credit_utilization:.1f}%"
        }
