class FraudRules:
	@staticmethod
	def is_suspicious(amount: float) -> bool:
		return amount > 10000
