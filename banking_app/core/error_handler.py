"""
Group 12 Bank - Comprehensive Error Handling System
Deployment-ready error management and logging
"""

import logging
import traceback
import sys
from typing import Any, Dict, Optional
from PyQt6.QtWidgets import QMessageBox, QWidget
from PyQt6.QtCore import QObject, pyqtSignal
from datetime import datetime


class ErrorHandler(QObject):
    """Centralized error handling system for the banking application"""
    
    error_occurred = pyqtSignal(str, str)  # error_type, error_message
    
    def __init__(self):
        super().__init__()
        self.setup_logging()
        
    def setup_logging(self):
        """Setup comprehensive logging system"""
        # Create logger
        self.logger = logging.getLogger('banking_app')
        self.logger.setLevel(logging.INFO)
        
        # Create formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        # File handler
        file_handler = logging.FileHandler('logs/error_handler.log')
        file_handler.setLevel(logging.ERROR)
        file_handler.setFormatter(formatter)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.WARNING)
        console_handler.setFormatter(formatter)
        
        # Add handlers
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
    
    def handle_error(self, error: Exception, context: str = "", 
                    show_user: bool = True, parent: Optional[QWidget] = None) -> None:
        """Handle errors with comprehensive logging and user notification"""
        
        error_type = type(error).__name__
        error_message = str(error)
        
        # Log the error
        self.logger.error(
            f"Error in {context}: {error_type} - {error_message}\n"
            f"Traceback: {traceback.format_exc()}"
        )
        
        # Emit signal for other components
        self.error_occurred.emit(error_type, error_message)
        
        # Show user-friendly message if requested
        if show_user:
            self._show_user_error(error_type, error_message, context, parent)
    
    def _show_user_error(self, error_type: str, error_message: str, 
                        context: str, parent: Optional[QWidget] = None):
        """Show user-friendly error message"""
        
        # Map technical errors to user-friendly messages
        user_messages = {
            'AuthenticationError': 'Login failed. Please check your credentials.',
            'UserNotFoundError': 'User not found. Please check your username.',
            'InsufficientFundsError': 'Insufficient funds for this transaction.',
            'InvalidAmountError': 'Please enter a valid amount.',
            'NetworkError': 'Network connection failed. Please try again.',
            'DatabaseError': 'Database error occurred. Please try again later.',
            'ValidationError': 'Please check your input and try again.',
            'TypeError': 'Invalid data format. Please try again.',
            'ValueError': 'Invalid value entered. Please check your input.',
            'AttributeError': 'System error occurred. Please restart the application.',
            'ConnectionError': 'Connection failed. Please check your internet connection.',
            'TimeoutError': 'Request timed out. Please try again.',
            'PermissionError': 'Access denied. Please contact support.',
            'FileNotFoundError': 'Required file not found. Please contact support.',
            'MemoryError': 'Insufficient memory. Please restart the application.',
            'KeyboardInterrupt': 'Operation cancelled by user.',
        }
        
        # Get user-friendly message
        user_message = user_messages.get(error_type, 'An unexpected error occurred. Please try again.')
        
        # Create detailed message
        if context:
            detailed_message = f"{user_message}\n\nContext: {context}"
        else:
            detailed_message = user_message
        
        # Show message box
        msg_box = QMessageBox(parent)
        msg_box.setIcon(QMessageBox.Icon.Critical)
        msg_box.setWindowTitle("Error")
        msg_box.setText(user_message)
        msg_box.setDetailedText(f"Technical Details:\nError Type: {error_type}\nMessage: {error_message}")
        msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
        msg_box.exec()
    
    def handle_qt_error(self, error: Exception, widget: QWidget = None):
        """Handle Qt-specific errors"""
        context = f"Qt Widget: {type(widget).__name__}" if widget else "Qt System"
        self.handle_error(error, context, show_user=True, parent=widget)
    
    def handle_authentication_error(self, error: Exception, username: str = ""):
        """Handle authentication-specific errors"""
        context = f"Authentication for user: {username}" if username else "Authentication"
        self.handle_error(error, context, show_user=True)
    
    def handle_transaction_error(self, error: Exception, transaction_type: str = ""):
        """Handle transaction-specific errors"""
        context = f"Transaction: {transaction_type}" if transaction_type else "Transaction"
        self.handle_error(error, context, show_user=True)
    
    def handle_network_error(self, error: Exception, operation: str = ""):
        """Handle network-related errors"""
        context = f"Network operation: {operation}" if operation else "Network"
        self.handle_error(error, context, show_user=True)
    
    def handle_database_error(self, error: Exception, operation: str = ""):
        """Handle database-related errors"""
        context = f"Database operation: {operation}" if operation else "Database"
        self.handle_error(error, context, show_user=True)
    
    def log_info(self, message: str, context: str = ""):
        """Log informational message"""
        if context:
            self.logger.info(f"{context}: {message}")
        else:
            self.logger.info(message)
    
    def log_warning(self, message: str, context: str = ""):
        """Log warning message"""
        if context:
            self.logger.warning(f"{context}: {message}")
        else:
            self.logger.warning(message)
    
    def log_debug(self, message: str, context: str = ""):
        """Log debug message"""
        if context:
            self.logger.debug(f"{context}: {message}")
        else:
            self.logger.debug(message)


# Global error handler instance
error_handler = ErrorHandler()


def handle_error(error: Exception, context: str = "", show_user: bool = True, parent: Optional[QWidget] = None):
    """Global function to handle errors"""
    error_handler.handle_error(error, context, show_user, parent)


def handle_qt_error(error: Exception, widget: QWidget = None):
    """Global function to handle Qt errors"""
    error_handler.handle_qt_error(error, widget)


def log_info(message: str, context: str = ""):
    """Global function to log info"""
    error_handler.log_info(message, context)


def log_warning(message: str, context: str = ""):
    """Global function to log warning"""
    error_handler.log_warning(message, context)


def log_debug(message: str, context: str = ""):
    """Global function to log debug"""
    error_handler.log_debug(message, context)
