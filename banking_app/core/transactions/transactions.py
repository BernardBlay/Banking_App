from typing import TypedDict, List


class Transaction(TypedDict):
	type: str
	amount: float
	timestamp: str
	balance_after: float


class TransactionStore:
	def __init__(self) -> None:
		self.items: List[Transaction] = []
