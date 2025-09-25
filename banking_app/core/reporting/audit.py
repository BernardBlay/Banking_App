from __future__ import annotations
import csv
from pathlib import Path
from typing import Dict, Any


LOG_PATH = Path('audit_log.csv')


def record_tx(tx: Dict[str, Any]) -> None:
	header = ['timestamp', 'account_number', 'owner', 'type', 'amount', 'balance_after']
	exists = LOG_PATH.exists()
	with LOG_PATH.open('a', newline='') as f:
		writer = csv.DictWriter(f, fieldnames=header)
		if not exists:
			writer.writeheader()
		writer.writerow({k: tx.get(k) for k in header})
