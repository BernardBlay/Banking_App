from .base import Account
from banking_app.core.exceptions.banking_exceptions import (
    InvalidAmountError, InsufficientFundsError, TransactionError
)
from banking_app.core.config.settings import config


class CheckingAccount(Account):
	def __init__(self, account_number: str, owner: str, balance: float = 0.0, status: str = 'ACTIVE'):
		super().__init__(account_number, owner, balance, status)
		# Load configuration
		checking_config = config.get_account_config("checking")
		self.MONTHLY_FEE = checking_config.get("monthly_fee", 5.0)
		self.OVERDRAFT_LIMIT = checking_config.get("overdraft_limit", 100.0)
		self.OVERDRAFT_FEE = checking_config.get("overdraft_fee", 25.0)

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
		
		projected = self._balance - amount
		if projected < -self.OVERDRAFT_LIMIT:
			raise InsufficientFundsError(
				account_number=self._account_number,
				requested_amount=amount,
				available_balance=self._balance + self.OVERDRAFT_LIMIT
			)
		
		try:
			self._fraud_check(amount)
			self._balance = projected
			self._add_tx('WITHDRAW', amount)
			
			# Apply overdraft fee if balance goes negative
			if self._balance < 0:
				self._balance -= self.OVERDRAFT_FEE
				self._add_tx('OVERDRAFT_FEE', self.OVERDRAFT_FEE)
		except Exception as e:
			raise TransactionError("WITHDRAW", self._account_number, str(e))

	def calculate_interest(self) -> float:
		return 0.0
