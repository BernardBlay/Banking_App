from __future__ import annotations
import requests
import time
from typing import Dict, Any, Optional
from datetime import datetime, timedelta
from banking_app.core.config.settings import config
from banking_app.core.exceptions.banking_exceptions import BankingException


class ExchangeRateAPI:
    """Handles real-time currency exchange rate fetching."""
    
    def __init__(self):
        self.api_config = config.get_api_config("currency_exchange")
        self.base_url = self.api_config.get("base_url", "https://api.exchangerate-api.com/v4/latest/USD")
        self.api_key = self.api_config.get("api_key", "")
        self.update_interval = self.api_config.get("update_interval_minutes", 60) * 60  # Convert to seconds
        self.last_update = 0
        self.rates: Dict[str, float] = {}
        self.supported_currencies = ["USD", "EUR", "GBP", "JPY", "CAD", "AUD", "CHF", "CNY", "GHS"]
    
    def _is_update_needed(self) -> bool:
        """Check if exchange rates need to be updated."""
        return time.time() - self.last_update > self.update_interval
    
    def _fetch_rates(self) -> Dict[str, float]:
        """Fetch exchange rates from API."""
        try:
            headers = {}
            if self.api_key:
                headers["Authorization"] = f"Bearer {self.api_key}"
            
            response = requests.get(self.base_url, headers=headers, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            return data.get("rates", {})
        
        except requests.exceptions.RequestException as e:
            raise BankingException(
                message=f"Failed to fetch exchange rates: {str(e)}",
                error_code="EXCHANGE_API_ERROR"
            )
        except Exception as e:
            raise BankingException(
                message=f"Error processing exchange rates: {str(e)}",
                error_code="EXCHANGE_API_ERROR"
            )
    
    def get_rate(self, from_currency: str, to_currency: str) -> float:
        """
        Get exchange rate between two currencies.
        
        Args:
            from_currency: Source currency code
            to_currency: Target currency code
            
        Returns:
            Exchange rate (amount of to_currency per 1 from_currency)
        """
        if from_currency == to_currency:
            return 1.0
        
        if self._is_update_needed() or not self.rates:
            self.rates = self._fetch_rates()
            self.last_update = time.time()
        
        # If using a different base currency, we need to convert
        if from_currency != "USD":
            if from_currency not in self.rates:
                raise BankingException(
                    message=f"Currency {from_currency} not supported",
                    error_code="UNSUPPORTED_CURRENCY"
                )
            from_rate = self.rates[from_currency]
        else:
            from_rate = 1.0
        
        if to_currency not in self.rates:
            raise BankingException(
                message=f"Currency {to_currency} not supported",
                error_code="UNSUPPORTED_CURRENCY"
            )
        
        to_rate = self.rates[to_currency]
        
        # Convert from USD-based rates to direct conversion
        if from_currency == "USD":
            return to_rate
        else:
            return to_rate / from_rate
    
    def convert_amount(self, amount: float, from_currency: str, to_currency: str) -> float:
        """
        Convert amount from one currency to another.
        
        Args:
            amount: Amount to convert
            from_currency: Source currency code
            to_currency: Target currency code
            
        Returns:
            Converted amount
        """
        rate = self.get_rate(from_currency, to_currency)
        return amount * rate
    
    def get_supported_currencies(self) -> list[str]:
        """Get list of supported currencies."""
        return self.supported_currencies.copy()
    
    def get_all_rates(self) -> Dict[str, float]:
        """Get all current exchange rates."""
        if self._is_update_needed() or not self.rates:
            self.rates = self._fetch_rates()
            self.last_update = time.time()
        
        return self.rates.copy()
    
    def is_currency_supported(self, currency: str) -> bool:
        """Check if a currency is supported."""
        return currency in self.supported_currencies


# Global exchange rate API instance
exchange_api = ExchangeRateAPI()
