from __future__ import annotations
import requests

API_URL = 'https://api.exchangerate.host/latest'


def convert(amount: float, from_ccy: str, to_ccy: str) -> float:
	params = {'base': from_ccy, 'symbols': to_ccy}
	r = requests.get(API_URL, params=params, timeout=10)
	r.raise_for_status()
	rates = r.json().get('rates', {})
	rate = float(rates.get(to_ccy, 0.0))
	return amount * rate
