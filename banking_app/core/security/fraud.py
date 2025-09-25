from __future__ import annotations
from datetime import datetime, timedelta, timezone
from typing import Dict, Any, List, Set
from enum import Enum


class AlertLevel(Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class FraudAlert:
    def __init__(self, alert_id: str, account_number: str, alert_type: str,
                 description: str, level: AlertLevel, transaction_data: Dict[str, Any]):
        self._alert_id = alert_id
        self._account_number = account_number
        self._alert_type = alert_type
        self._description = description
        self._level = level
        self._transaction_data = transaction_data
        self._created_date = datetime.now(timezone.utc)
        self._resolved = False
        self._resolved_date = None

    @property
    def alert_id(self) -> str:
        return self._alert_id

    @property
    def account_number(self) -> str:
        return self._account_number

    @property
    def alert_type(self) -> str:
        return self._alert_type

    @property
    def description(self) -> str:
        return self._description

    @property
    def level(self) -> AlertLevel:
        return self._level

    @property
    def created_date(self) -> datetime:
        return self._created_date

    @property
    def resolved(self) -> bool:
        return self._resolved

    def resolve(self) -> None:
        self._resolved = True
        self._resolved_date = datetime.now(timezone.utc)

    def to_dict(self) -> Dict[str, Any]:
        return {
            'alert_id': self._alert_id,
            'account_number': self._account_number,
            'alert_type': self._alert_type,
            'description': self._description,
            'level': self._level.value,
            'created_date': self._created_date.isoformat(),
            'resolved': self._resolved,
            'resolved_date': self._resolved_date.isoformat() if self._resolved_date else None,
            'transaction_data': self._transaction_data
        }


class FraudDetector:
    def __init__(self):
        self._transaction_history: Dict[str, List[Dict[str, Any]]] = {}
        self._suspicious_patterns: Set[str] = set()
        self._velocity_limits: Dict[str, float] = {
            'daily_limit': 5000.0,
            'hourly_limit': 1000.0,
            'transaction_limit': 10000.0
        }

    def analyze_transaction(self, account_number: str, transaction: Dict[str, Any]) -> List[FraudAlert]:
        alerts = []
        
        # Initialize account history if needed
        if account_number not in self._transaction_history:
            self._transaction_history[account_number] = []

        # Add current transaction to history
        self._transaction_history[account_number].append(transaction)

        # Check various fraud patterns
        alerts.extend(self._check_velocity(account_number, transaction))
        alerts.extend(self._check_amount_patterns(account_number, transaction))
        alerts.extend(self._check_time_patterns(account_number, transaction))
        alerts.extend(self._check_location_patterns(account_number, transaction))

        return alerts

    def _check_velocity(self, account_number: str, transaction: Dict[str, Any]) -> List[FraudAlert]:
        alerts = []
        now = datetime.now(timezone.utc)
        recent_transactions = [
            tx for tx in self._transaction_history[account_number]
            if (now - datetime.fromisoformat(tx['timestamp'])).total_seconds() < 3600  # Last hour
        ]

        # Check hourly velocity
        hourly_total = sum(tx['amount'] for tx in recent_transactions)
        if hourly_total > self._velocity_limits['hourly_limit']:
            alert = FraudAlert(
                f"VEL_{len(self._suspicious_patterns) + 1:06d}",
                account_number,
                "VELOCITY_CHECK",
                f"High transaction velocity: ${hourly_total:.2f} in last hour",
                AlertLevel.HIGH,
                transaction
            )
            alerts.append(alert)

        return alerts

    def _check_amount_patterns(self, account_number: str, transaction: Dict[str, Any]) -> List[FraudAlert]:
        alerts = []
        amount = transaction['amount']

        # Check for unusually large amounts
        if amount > self._velocity_limits['transaction_limit']:
            alert = FraudAlert(
                f"AMT_{len(self._suspicious_patterns) + 1:06d}",
                account_number,
                "LARGE_AMOUNT",
                f"Unusually large transaction: ${amount:.2f}",
                AlertLevel.MEDIUM,
                transaction
            )
            alerts.append(alert)

        # Check for round numbers (potential fraud indicator)
        if amount % 100 == 0 and amount > 1000:
            alert = FraudAlert(
                f"RND_{len(self._suspicious_patterns) + 1:06d}",
                account_number,
                "ROUND_AMOUNT",
                f"Suspicious round amount: ${amount:.2f}",
                AlertLevel.LOW,
                transaction
            )
            alerts.append(alert)

        return alerts

    def _check_time_patterns(self, account_number: str, transaction: Dict[str, Any]) -> List[FraudAlert]:
        alerts = []
        transaction_time = datetime.fromisoformat(transaction['timestamp'])
        
        # Check for transactions outside normal hours (2 AM - 6 AM)
        if 2 <= transaction_time.hour <= 6:
            alert = FraudAlert(
                f"TIME_{len(self._suspicious_patterns) + 1:06d}",
                account_number,
                "UNUSUAL_TIME",
                f"Transaction during unusual hours: {transaction_time.strftime('%H:%M')}",
                AlertLevel.MEDIUM,
                transaction
            )
            alerts.append(alert)

        return alerts

    def _check_location_patterns(self, account_number: str, transaction: Dict[str, Any]) -> List[FraudAlert]:
        alerts = []
        # This would check for transactions from unusual locations
        # For now, we'll implement a simple check for international transactions
        if 'location' in transaction and transaction['location'] != 'US':
            alert = FraudAlert(
                f"LOC_{len(self._suspicious_patterns) + 1:06d}",
                account_number,
                "INTERNATIONAL",
                f"International transaction from {transaction['location']}",
                AlertLevel.MEDIUM,
                transaction
            )
            alerts.append(alert)

        return alerts


class SecurityManager:
    def __init__(self):
        self._fraud_detector = FraudDetector()
        self._alerts: Dict[str, FraudAlert] = {}
        self._blocked_accounts: Set[str] = set()

    def analyze_transaction(self, account_number: str, transaction: Dict[str, Any]) -> List[FraudAlert]:
        alerts = self._fraud_detector.analyze_transaction(account_number, transaction)
        
        for alert in alerts:
            self._alerts[alert.alert_id] = alert
            
            # Auto-block for critical alerts
            if alert.level == AlertLevel.CRITICAL:
                self._blocked_accounts.add(account_number)

        return alerts

    def get_active_alerts(self, account_number: str = None) -> List[FraudAlert]:
        if account_number:
            return [alert for alert in self._alerts.values() 
                   if alert.account_number == account_number and not alert.resolved]
        return [alert for alert in self._alerts.values() if not alert.resolved]

    def resolve_alert(self, alert_id: str) -> None:
        if alert_id in self._alerts:
            self._alerts[alert_id].resolve()

    def is_account_blocked(self, account_number: str) -> bool:
        return account_number in self._blocked_accounts

    def unblock_account(self, account_number: str) -> None:
        self._blocked_accounts.discard(account_number)
