from __future__ import annotations
import os
from typing import Dict, Any, Optional
from pathlib import Path
import json


class Config:
    """Configuration management for the banking application."""
    
    def __init__(self, config_file: str = "config.json"):
        self.config_file = Path(config_file)
        self._config: Dict[str, Any] = {}
        self._load_config()
    
    def _load_config(self) -> None:
        """Load configuration from file or create default."""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    self._config = json.load(f)
            except Exception:
                self._create_default_config()
        else:
            self._create_default_config()
    
    def _create_default_config(self) -> None:
        """Create default configuration."""
        self._config = {
            "database": {
                "path": "banking_app.db",
                "backup_enabled": True,
                "backup_interval_hours": 24
            },
            "security": {
                "password_min_length": 8,
                "password_require_special": True,
                "session_timeout_hours": 24,
                "max_login_attempts": 5,
                "lockout_duration_minutes": 30,
                "encryption_enabled": True
            },
            "fraud_detection": {
                "enabled": True,
                "transaction_limit": 10000.0,
                "daily_limit": 5000.0,
                "hourly_limit": 1000.0,
                "velocity_check_enabled": True,
                "pattern_analysis_enabled": True
            },
            "accounts": {
                "checking": {
                    "monthly_fee": 5.0,
                    "overdraft_limit": 100.0,
                    "overdraft_fee": 25.0
                },
                "savings": {
                    "interest_rate": 0.02,
                    "minimum_balance": 100.0,
                    "monthly_fee": 0.0
                },
                "credit": {
                    "interest_rate": 0.18,
                    "credit_limit": 5000.0,
                    "minimum_payment_rate": 0.02
                }
            },
            "api": {
                "currency_exchange": {
                    "enabled": True,
                    "api_key": "",
                    "base_url": "https://api.exchangerate-api.com/v4/latest/USD",
                    "update_interval_minutes": 60
                }
            },
            "logging": {
                "level": "INFO",
                "file_enabled": True,
                "console_enabled": True,
                "max_file_size_mb": 10,
                "backup_count": 5
            },
            "gui": {
                "theme": "default",
                "window_size": [1200, 800],
                "auto_save_interval_minutes": 5
            }
        }
        self.save_config()
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value using dot notation."""
        keys = key.split('.')
        value = self._config
        
        try:
            for k in keys:
                value = value[k]
            return value
        except (KeyError, TypeError):
            return default
    
    def set(self, key: str, value: Any) -> None:
        """Set configuration value using dot notation."""
        keys = key.split('.')
        config = self._config
        
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        config[keys[-1]] = value
        self.save_config()
    
    def save_config(self) -> None:
        """Save configuration to file."""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self._config, f, indent=2)
        except Exception as e:
            print(f"Failed to save config: {e}")
    
    def get_database_config(self) -> Dict[str, Any]:
        """Get database configuration."""
        return self.get("database", {})
    
    def get_security_config(self) -> Dict[str, Any]:
        """Get security configuration."""
        return self.get("security", {})
    
    def get_fraud_config(self) -> Dict[str, Any]:
        """Get fraud detection configuration."""
        return self.get("fraud_detection", {})
    
    def get_account_config(self, account_type: str) -> Dict[str, Any]:
        """Get account-specific configuration."""
        return self.get(f"accounts.{account_type}", {})
    
    def get_api_config(self, api_name: str) -> Dict[str, Any]:
        """Get API configuration."""
        return self.get(f"api.{api_name}", {})
    
    def update_from_env(self) -> None:
        """Update configuration from environment variables."""
        env_mappings = {
            "BANKING_DB_PATH": "database.path",
            "BANKING_SESSION_TIMEOUT": "security.session_timeout_hours",
            "BANKING_MAX_LOGIN_ATTEMPTS": "security.max_login_attempts",
            "BANKING_FRAUD_ENABLED": "fraud_detection.enabled",
            "BANKING_TRANSACTION_LIMIT": "fraud_detection.transaction_limit",
            "BANKING_LOG_LEVEL": "logging.level"
        }
        
        for env_var, config_key in env_mappings.items():
            value = os.getenv(env_var)
            if value is not None:
                # Convert string values to appropriate types
                if config_key in ["security.session_timeout_hours", "security.max_login_attempts"]:
                    value = int(value)
                elif config_key in ["fraud_detection.transaction_limit"]:
                    value = float(value)
                elif config_key in ["fraud_detection.enabled"]:
                    value = value.lower() in ("true", "1", "yes")
                
                self.set(config_key, value)


# Global configuration instance
config = Config()
config.update_from_env()
