"""
Comprehensive test suite for fraud detection and security.
"""
import unittest
import sys
import os
from datetime import datetime, timedelta, timezone

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from banking_app.core.security.fraud import FraudDetector, SecurityManager, AlertLevel


class TestFraudDetection(unittest.TestCase):
    
    def setUp(self):
        self.fraud_detector = FraudDetector()
        self.security_manager = SecurityManager()
        self.account_number = "TEST123456"
    
    def test_velocity_check(self):
        """Test transaction velocity fraud detection."""
        # Create multiple transactions within short time frame
        base_transaction = {
            'timestamp': datetime.now(timezone.utc).isoformat(),
            'amount': 300.0,
            'type': 'WITHDRAW',
            'account_number': self.account_number
        }
        
        # Add multiple transactions
        alerts = []
        for i in range(5):
            transaction = base_transaction.copy()
            transaction['amount'] = 300.0 + i * 50  # Varying amounts
            alerts.extend(self.fraud_detector.analyze_transaction(self.account_number, transaction))
        
        # Should trigger velocity alert
        velocity_alerts = [alert for alert in alerts if alert.alert_type == "VELOCITY_CHECK"]
        self.assertTrue(len(velocity_alerts) > 0, "Should generate velocity fraud alert")
    
    def test_large_amount_detection(self):
        """Test detection of unusually large transactions."""
        large_transaction = {
            'timestamp': datetime.now(timezone.utc).isoformat(),
            'amount': 15000.0,  # Above typical limit
            'type': 'WITHDRAW',
            'account_number': self.account_number
        }
        
        alerts = self.fraud_detector.analyze_transaction(self.account_number, large_transaction)
        large_amount_alerts = [alert for alert in alerts if alert.alert_type == "LARGE_AMOUNT"]
        
        self.assertTrue(len(large_amount_alerts) > 0, "Should detect large amount transaction")
        self.assertEqual(large_amount_alerts[0].level, AlertLevel.MEDIUM)
    
    def test_unusual_time_detection(self):
        """Test detection of transactions at unusual hours."""
        # Create transaction at 3 AM
        unusual_time = datetime.now(timezone.utc).replace(hour=3, minute=0, second=0)
        
        unusual_transaction = {
            'timestamp': unusual_time.isoformat(),
            'amount': 500.0,
            'type': 'WITHDRAW',
            'account_number': self.account_number
        }
        
        alerts = self.fraud_detector.analyze_transaction(self.account_number, unusual_transaction)
        time_alerts = [alert for alert in alerts if alert.alert_type == "UNUSUAL_TIME"]
        
        self.assertTrue(len(time_alerts) > 0, "Should detect unusual time transaction")
    
    def test_round_amount_detection(self):
        """Test detection of suspicious round amounts."""
        round_transaction = {
            'timestamp': datetime.now(timezone.utc).isoformat(),
            'amount': 2000.0,  # Round amount over $1000
            'type': 'WITHDRAW',
            'account_number': self.account_number
        }
        
        alerts = self.fraud_detector.analyze_transaction(self.account_number, round_transaction)
        round_alerts = [alert for alert in alerts if alert.alert_type == "ROUND_AMOUNT"]
        
        self.assertTrue(len(round_alerts) > 0, "Should detect suspicious round amount")
        self.assertEqual(round_alerts[0].level, AlertLevel.LOW)
    
    def test_international_transaction_detection(self):
        """Test detection of international transactions."""
        international_transaction = {
            'timestamp': datetime.now(timezone.utc).isoformat(),
            'amount': 1000.0,
            'type': 'WITHDRAW',
            'account_number': self.account_number,
            'location': 'RU'  # Russia
        }
        
        alerts = self.fraud_detector.analyze_transaction(self.account_number, international_transaction)
        intl_alerts = [alert for alert in alerts if alert.alert_type == "INTERNATIONAL"]
        
        self.assertTrue(len(intl_alerts) > 0, "Should detect international transaction")
        self.assertEqual(intl_alerts[0].level, AlertLevel.MEDIUM)
    
    def test_security_manager_integration(self):
        """Test security manager's handling of fraud alerts."""
        suspicious_transaction = {
            'timestamp': datetime.now(timezone.utc).isoformat(),
            'amount': 15000.0,
            'type': 'WITHDRAW',
            'account_number': self.account_number
        }
        
        alerts = self.security_manager.analyze_transaction(self.account_number, suspicious_transaction)
        
        # Check that alerts are stored
        active_alerts = self.security_manager.get_active_alerts(self.account_number)
        self.assertTrue(len(active_alerts) > 0, "Should store active alerts")
        
        # Test alert resolution
        if alerts:
            alert_id = alerts[0].alert_id
            self.security_manager.resolve_alert(alert_id)
            
            resolved_alerts = self.security_manager.get_active_alerts(self.account_number)
            self.assertEqual(len(resolved_alerts), len(active_alerts) - 1, "Should resolve alert")
    
    def test_account_blocking(self):
        """Test automatic account blocking for critical alerts."""
        # This would require implementing critical alert logic
        # For now, test the blocking mechanism
        
        self.assertFalse(self.security_manager.is_account_blocked(self.account_number))
        
        # Manually block account for testing
        self.security_manager._blocked_accounts.add(self.account_number)
        self.assertTrue(self.security_manager.is_account_blocked(self.account_number))
        
        # Test unblocking
        self.security_manager.unblock_account(self.account_number)
        self.assertFalse(self.security_manager.is_account_blocked(self.account_number))
    
    def test_alert_serialization(self):
        """Test fraud alert serialization to dictionary."""
        transaction = {
            'timestamp': datetime.now(timezone.utc).isoformat(),
            'amount': 5000.0,
            'type': 'WITHDRAW',
            'account_number': self.account_number
        }
        
        alerts = self.fraud_detector.analyze_transaction(self.account_number, transaction)
        
        if alerts:
            alert_dict = alerts[0].to_dict()
            
            required_keys = ['alert_id', 'account_number', 'alert_type', 'description', 
                           'level', 'created_date', 'resolved']
            
            for key in required_keys:
                self.assertIn(key, alert_dict, f"Alert dictionary should contain {key}")
            
            self.assertEqual(alert_dict['account_number'], self.account_number)
            self.assertFalse(alert_dict['resolved'])


if __name__ == '__main__':
    unittest.main()