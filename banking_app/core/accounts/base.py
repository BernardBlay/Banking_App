from __future__ import annotations
from abc import ABC, ABCMeta, abstractmethod
from datetime import datetime, timezone
from typing import List, Dict, Any, Callable
from banking_app.core.reporting.audit import record_tx
from banking_app.core.exceptions.banking_exceptions import (
    InvalidAmountError, FraudDetectionError, TransactionError
)
from banking_app.core.config.settings import config


class AccountMeta(ABCMeta):
	registry: Dict[str, type] = {}

	def __new__(mcls, name, bases, namespace):
		cls = super().__new__(mcls, name, bases, namespace)
		if name not in {'Account'}:
			mcls.registry[name] = cls
		return cls


class Account(ABC, metaclass=AccountMeta):
	def __init__(self, account_number: str, owner: str, balance: float = 0.0, status: str = 'ACTIVE') -> None:
		self._account_number = account_number
		self._owner = owner
		self._balance = float(balance)
		self._status = status
		self._transactions: List[Dict[str, Any]] = []
		self._observers: List[Callable[[Dict[str, Any]], None]] = []

	@property
	def account_number(self) -> str:
		return self._account_number

	@property
	def owner(self) -> str:
		return self._owner

	@property
	def balance(self) -> float:
		return self._balance

	@property
	def status(self) -> str:
		return self._status

	@status.setter
	def status(self, value: str) -> None:
		if value not in {'ACTIVE', 'FROZEN', 'CLOSED'}:
			raise ValueError('Invalid status')
		self._status = value

	def subscribe(self, callback: Callable[[Dict[str, Any]], None]) -> None:
		self._observers.append(callback)

	def _notify(self, tx: Dict[str, Any]) -> None:
		for cb in list(self._observers):
			try:
				cb(tx)
			except Exception:
				pass

	def _add_tx(self, tx_type: str, amount: float) -> None:
		tx = {
			'timestamp': datetime.now(timezone.utc).isoformat(timespec='seconds'),
			'type': tx_type,
			'amount': float(amount),
			'balance_after': self._balance,
			'account_number': self._account_number,
			'owner': self._owner,
		}
		self._transactions.append(tx)
		try:
			record_tx(tx)
		except Exception:
			pass
		self._notify(tx)

	@property
	def transaction_history(self) -> List[Dict[str, Any]]:
		return list(self._transactions)

	def _fraud_check(self, amount: float) -> None:
		fraud_config = config.get_fraud_config()
		if not fraud_config.get("enabled", True):
			return
		
		transaction_limit = fraud_config.get("transaction_limit", 10000.0)
		if amount > transaction_limit:
			raise FraudDetectionError(
				account_number=self._account_number,
				transaction_type="TRANSACTION",
				amount=amount,
				reason=f"Transaction amount ${amount:.2f} exceeds limit of ${transaction_limit:.2f}"
			)

	@abstractmethod
	def deposit(self, amount: float) -> None:
		raise NotImplementedError

	@abstractmethod
	def withdraw(self, amount: float) -> None:
		raise NotImplementedError

	@abstractmethod
	def calculate_interest(self) -> float:
		raise NotImplementedError
