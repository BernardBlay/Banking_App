from __future__ import annotations
from typing import Dict


class Portfolio:
	def __init__(self) -> None:
		self.positions: Dict[str, float] = {}

	def buy(self, symbol: str, quantity: float) -> None:
		self.positions[symbol] = self.positions.get(symbol, 0.0) + quantity

	def sell(self, symbol: str, quantity: float) -> None:
		current = self.positions.get(symbol, 0.0)
		if quantity > current:
			raise ValueError('Insufficient position')
		self.positions[symbol] = current - quantity
