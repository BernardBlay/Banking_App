"""
Comprehensive logging system for the banking application.
"""
from __future__ import annotations
import logging
import logging.handlers
from pathlib import Path
from typing import Optional
from banking_app.core.config.settings import config


class BankingLogger:
    """Centralized logging system for the banking application."""
    
    _instance: Optional['BankingLogger'] = None
    _initialized: bool = False
    
    def __new__(cls) -> 'BankingLogger':
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        self._setup_logging()
        self._initialized = True
    
    def _setup_logging(self) -> None:
        """Set up logging configuration."""
        log_config = config.get("logging", {})
        log_level = getattr(logging, log_config.get("level", "INFO").upper())
        
        # Create logs directory
        logs_dir = Path("logs")
        logs_dir.mkdir(exist_ok=True)
        
        # Configure root logger
        self.logger = logging.getLogger("banking_app")
        self.logger.setLevel(log_level)
        
        # Clear existing handlers
        self.logger.handlers.clear()
        
        # File handler with rotation
        if log_config.get("file_enabled", True):
            file_handler = logging.handlers.RotatingFileHandler(
                logs_dir / "banking_app.log",
                maxBytes=log_config.get("max_file_size_mb", 10) * 1024 * 1024,
                backupCount=log_config.get("backup_count", 5)
            )
            file_formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(module)s:%(funcName)s:%(lineno)d - %(message)s'
            )
            file_handler.setFormatter(file_formatter)
            self.logger.addHandler(file_handler)
        
        # Console handler
        if log_config.get("console_enabled", True):
            console_handler = logging.StreamHandler()
            console_formatter = logging.Formatter(
                '%(asctime)s - %(levelname)s - %(message)s'
            )
            console_handler.setFormatter(console_formatter)
            self.logger.addHandler(console_handler)
        
        # Security audit logger (separate file)
        self.audit_logger = logging.getLogger("banking_app.audit")
        self.audit_logger.setLevel(logging.INFO)
        
        audit_handler = logging.handlers.RotatingFileHandler(
            logs_dir / "security_audit.log",
            maxBytes=50 * 1024 * 1024,  # 50MB
            backupCount=10
        )
        audit_formatter = logging.Formatter(
            '%(asctime)s - AUDIT - %(message)s'
        )
        audit_handler.setFormatter(audit_formatter)
        self.audit_logger.addHandler(audit_handler)
        
        # Transaction logger (separate file)
        self.transaction_logger = logging.getLogger("banking_app.transactions")
        self.transaction_logger.setLevel(logging.INFO)
        
        tx_handler = logging.handlers.RotatingFileHandler(
            logs_dir / "transactions.log",
            maxBytes=100 * 1024 * 1024,  # 100MB
            backupCount=20
        )
        tx_formatter = logging.Formatter(
            '%(asctime)s - TX - %(message)s'
        )
        tx_handler.setFormatter(tx_formatter)
        self.transaction_logger.addHandler(tx_handler)
    
    def get_logger(self, name: str = "") -> logging.Logger:
        """Get a logger instance."""
        if name:
            return logging.getLogger(f"banking_app.{name}")
        return self.logger
    
    def log_transaction(self, account_number: str, transaction_type: str, 
                       amount: float, user_id: str = "", additional_info: str = ""):
        """Log transaction details."""
        message = f"Account: {account_number} | Type: {transaction_type} | Amount: ${amount:.2f}"
        if user_id:
            message += f" | User: {user_id}"
        if additional_info:
            message += f" | Info: {additional_info}"
        
        self.transaction_logger.info(message)
    
    def log_security_event(self, event_type: str, user_id: str = "", 
                          account_number: str = "", details: str = ""):
        """Log security-related events."""
        message = f"Event: {event_type}"
        if user_id:
            message += f" | User: {user_id}"
        if account_number:
            message += f" | Account: {account_number}"
        if details:
            message += f" | Details: {details}"
        
        self.audit_logger.warning(message)
    
    def log_fraud_alert(self, alert_id: str, account_number: str, 
                       alert_type: str, level: str, description: str):
        """Log fraud detection alerts."""
        message = (f"FRAUD_ALERT | ID: {alert_id} | Account: {account_number} | "
                  f"Type: {alert_type} | Level: {level} | Description: {description}")
        
        self.audit_logger.critical(message)
    
    def log_login_attempt(self, username: str, success: bool, ip_address: str = ""):
        """Log login attempts."""
        status = "SUCCESS" if success else "FAILED"
        message = f"LOGIN_{status} | Username: {username}"
        if ip_address:
            message += f" | IP: {ip_address}"
        
        level = logging.INFO if success else logging.WARNING
        self.audit_logger.log(level, message)


# Global logger instance
banking_logger = BankingLogger()