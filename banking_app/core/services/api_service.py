"""
Enhanced API service layer for external integrations and services.
"""
from __future__ import annotations
import requests
import json
from typing import Dict, Any, Optional, List
from datetime import datetime, timedelta, timezone
from banking_app.core.config.settings import config
from banking_app.core.logging.logger import banking_logger
import asyncio
import aiohttp
from concurrent.futures import ThreadPoolExecutor
import threading
import time


class APIService:
    """Enhanced API service for external integrations."""
    
    def __init__(self):
        self.logger = banking_logger.get_logger("api_service")
        self._session = requests.Session()
        self._session.timeout = 30
        self._cache: Dict[str, Dict[str, Any]] = {}
        self._cache_lock = threading.Lock()
        self._executor = ThreadPoolExecutor(max_workers=5)
    
    def _get_headers(self, api_name: str) -> Dict[str, str]:
        """Get headers for API requests."""
        headers = {
            'User-Agent': 'BankingApp/1.0',
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
        
        # Add API-specific headers
        api_config = config.get_api_config(api_name)
        if api_key := api_config.get('api_key'):
            if api_name == 'currency_exchange':
                headers['Authorization'] = f'Bearer {api_key}'
        
        return headers
    
    def _is_cache_valid(self, cache_key: str, ttl_minutes: int) -> bool:
        """Check if cache entry is still valid."""
        with self._cache_lock:
            if cache_key not in self._cache:
                return False
            
            cached_time = datetime.fromisoformat(self._cache[cache_key]['timestamp'])
            expiry_time = cached_time + timedelta(minutes=ttl_minutes)
            return datetime.now() < expiry_time
    
    def _get_from_cache(self, cache_key: str) -> Optional[Any]:
        """Get data from cache."""
        with self._cache_lock:
            if cache_key in self._cache:
                return self._cache[cache_key]['data']
        return None
    
    def _set_cache(self, cache_key: str, data: Any) -> None:
        """Set data in cache."""
        with self._cache_lock:
            self._cache[cache_key] = {
                'data': data,
                'timestamp': datetime.now().isoformat()
            }
    
    def get_exchange_rates(self, base_currency: str = 'USD', 
                          target_currencies: List[str] = None) -> Dict[str, float]:
        """Get current exchange rates with caching."""
        cache_key = f"exchange_rates_{base_currency}"
        
        # Check cache first
        if self._is_cache_valid(cache_key, 60):  # 60 minutes TTL
            cached_data = self._get_from_cache(cache_key)
            if cached_data:
                self.logger.info(f"Using cached exchange rates for {base_currency}")
                return cached_data if not target_currencies else {
                    curr: rate for curr, rate in cached_data.items() 
                    if curr in target_currencies
                }
        
        try:
            fx_config = config.get_api_config('currency_exchange')
            if not fx_config.get('enabled', False):
                self.logger.warning("Currency exchange API is disabled")
                return {}
            
            url = fx_config.get('base_url', '').replace('USD', base_currency)
            headers = self._get_headers('currency_exchange')
            
            self.logger.info(f"Fetching exchange rates for {base_currency}")
            response = self._session.get(url, headers=headers)
            response.raise_for_status()
            
            data = response.json()
            rates = data.get('rates', {})
            
            # Cache the results
            self._set_cache(cache_key, rates)
            
            self.logger.info(f"Successfully fetched {len(rates)} exchange rates")
            
            if target_currencies:
                return {curr: rate for curr, rate in rates.items() if curr in target_currencies}
            
            return rates
            
        except requests.RequestException as e:
            self.logger.error(f"Failed to fetch exchange rates: {e}")
            # Return cached data if available, even if expired
            cached_data = self._get_from_cache(cache_key)
            if cached_data:
                self.logger.warning("Using expired cached exchange rates due to API failure")
                return cached_data
            return {}
        except Exception as e:
            self.logger.error(f"Unexpected error fetching exchange rates: {e}")
            return {}
    
    def convert_currency(self, amount: float, from_currency: str, 
                        to_currency: str) -> Optional[float]:
        """Convert currency amount."""
        if from_currency == to_currency:
            return amount
        
        try:
            rates = self.get_exchange_rates(from_currency, [to_currency])
            if to_currency in rates:
                converted = amount * rates[to_currency]
                self.logger.info(
                    f"Currency conversion: {amount:.2f} {from_currency} = "
                    f"{converted:.2f} {to_currency}"
                )
                return converted
            else:
                self.logger.error(f"Exchange rate not available for {to_currency}")
                return None
        except Exception as e:
            self.logger.error(f"Currency conversion failed: {e}")
            return None
    
    def validate_account_number(self, account_number: str, 
                               bank_code: str = None) -> Dict[str, Any]:
        """Validate external account number (mock implementation)."""
        # This would integrate with banking networks like ACH, SWIFT, etc.
        # For demo purposes, we'll simulate validation
        
        self.logger.info(f"Validating account number: {account_number}")
        
        # Simulate API delay
        time.sleep(0.5)
        
        # Simple validation logic (in real implementation, this would call external APIs)
        is_valid = (
            len(account_number) >= 8 and 
            account_number.isdigit() and
            not account_number.startswith('000')
        )
        
        result = {
            'account_number': account_number,
            'is_valid': is_valid,
            'bank_name': 'External Bank' if is_valid else None,
            'account_type': 'CHECKING' if is_valid else None,
            'validation_timestamp': datetime.now(timezone.utc).isoformat()
        }
        
        self.logger.info(f"Account validation result: {result}")
        return result
    
    def get_credit_score(self, user_id: str, ssn: str) -> Dict[str, Any]:
        """Get credit score from credit bureau (mock implementation)."""
        # This would integrate with credit bureaus like Experian, Equifax, TransUnion
        
        self.logger.info(f"Fetching credit score for user: {user_id}")
        
        # Simulate API delay
        time.sleep(1.0)
        
        # Mock credit score (in real implementation, this would call credit bureau APIs)
        import random
        random.seed(hash(user_id) % (2**32))  # Consistent score per user
        
        score = random.randint(580, 850)
        score_range = (
            'Excellent' if score >= 800 else
            'Very Good' if score >= 740 else
            'Good' if score >= 670 else
            'Fair' if score >= 580 else
            'Poor'
        )
        
        result = {
            'user_id': user_id,
            'credit_score': score,
            'score_range': score_range,
            'report_date': datetime.now(timezone.utc).isoformat(),
            'factors': [
                'Payment history: 35%',
                'Credit utilization: 30%',
                'Length of credit history: 15%',
                'Credit mix: 10%',
                'New credit: 10%'
            ]
        }
        
        self.logger.info(f"Credit score retrieved: {score} ({score_range})")
        return result
    
    def send_notification(self, notification_type: str, recipient: str, 
                         message: str, priority: str = 'normal') -> bool:
        """Send notifications via various channels."""
        # This would integrate with services like Twilio, SendGrid, etc.
        
        self.logger.info(
            f"Sending {notification_type} notification to {recipient}: {message}"
        )
        
        try:
            # Simulate notification sending
            time.sleep(0.2)
            
            # Mock success rate (95% success)
            import random
            success = random.random() < 0.95
            
            if success:
                self.logger.info(f"Notification sent successfully to {recipient}")
            else:
                self.logger.error(f"Failed to send notification to {recipient}")
            
            return success
            
        except Exception as e:
            self.logger.error(f"Notification sending failed: {e}")
            return False
    
    def verify_identity(self, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """Verify user identity against external databases."""
        # This would integrate with identity verification services
        
        self.logger.info(f"Verifying identity for user: {user_data.get('user_id', 'unknown')}")
        
        # Simulate verification process
        time.sleep(2.0)
        
        # Mock verification result
        confidence_score = 0.95  # 95% confidence
        
        result = {
            'user_id': user_data.get('user_id'),
            'verification_status': 'VERIFIED' if confidence_score > 0.8 else 'FAILED',
            'confidence_score': confidence_score,
            'verification_timestamp': datetime.now(timezone.utc).isoformat(),
            'checks_performed': [
                'Government ID verification',
                'Address verification',
                'Phone number verification',
                'Email verification'
            ]
        }
        
        self.logger.info(f"Identity verification completed: {result['verification_status']}")
        return result
    
    async def health_check(self) -> Dict[str, Any]:
        """Check health of external services."""
        services = {
            'currency_exchange': 'https://api.exchangerate-api.com/v4/latest/USD',
            'notification_service': 'https://httpbin.org/status/200',
            'credit_bureau': 'https://httpbin.org/status/200'
        }
        
        results = {}
        
        async with aiohttp.ClientSession() as session:
            for service_name, url in services.items():
                try:
                    start_time = time.time()
                    async with session.get(url, timeout=10) as response:
                        response_time = (time.time() - start_time) * 1000  # ms
                        
                        results[service_name] = {
                            'status': 'UP' if response.status == 200 else 'DOWN',
                            'response_time_ms': round(response_time, 2),
                            'status_code': response.status
                        }
                except Exception as e:
                    results[service_name] = {
                        'status': 'DOWN',
                        'error': str(e),
                        'response_time_ms': None
                    }
        
        return results
    
    def close(self):
        """Clean up resources."""
        self._session.close()
        self._executor.shutdown(wait=True)


# Global API service instance
api_service = APIService()