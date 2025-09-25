"""
Group 12 Bank - Deployment Configuration
Production-ready configuration settings
"""

import os
import sys
from pathlib import Path

# Application Configuration
APP_NAME = "Group 12 Bank"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "Ghana's Premier Banking Experience"

# Path Configuration
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"
CONFIG_DIR = BASE_DIR / "config"

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)
CONFIG_DIR.mkdir(exist_ok=True)

# Database Configuration
DATABASE_PATH = DATA_DIR / "banking_app.db"
BACKUP_DIR = DATA_DIR / "backups"

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_FILE = LOGS_DIR / "banking_app.log"
ERROR_LOG_FILE = LOGS_DIR / "error.log"

# Performance Configuration
MEMORY_WARNING_THRESHOLD = 80  # Percentage
CPU_WARNING_THRESHOLD = 90     # Percentage
SLOW_FUNCTION_THRESHOLD = 1.0  # Seconds

# Security Configuration
SESSION_TIMEOUT = 3600  # 1 hour in seconds
MAX_LOGIN_ATTEMPTS = 5
PASSWORD_MIN_LENGTH = 8

# UI Configuration
WINDOW_MIN_WIDTH = 1000
WINDOW_MIN_HEIGHT = 700
WINDOW_DEFAULT_WIDTH = 1200
WINDOW_DEFAULT_HEIGHT = 800

# Feature Flags
ENABLE_ERROR_HANDLING = True
ENABLE_PERFORMANCE_MONITORING = True
ENABLE_AUDIT_LOGGING = True
ENABLE_ANIMATIONS = False  # Disabled for stability

# Development vs Production
IS_PRODUCTION = os.getenv('BANKING_APP_ENV', 'development') == 'production'

if IS_PRODUCTION:
    # Production settings
    LOG_LEVEL = "WARNING"
    ENABLE_ANIMATIONS = False
    ENABLE_DEBUG_LOGGING = False
else:
    # Development settings
    LOG_LEVEL = "DEBUG"
    ENABLE_ANIMATIONS = False  # Still disabled for stability
    ENABLE_DEBUG_LOGGING = True


def get_database_url():
    """Get database connection URL"""
    return f"sqlite:///{DATABASE_PATH}"


def get_log_config():
    """Get logging configuration"""
    return {
        'version': 1,
        'disable_existing_loggers': False,
        'formatters': {
            'standard': {
                'format': LOG_FORMAT
            },
        },
        'handlers': {
            'default': {
                'level': LOG_LEVEL,
                'formatter': 'standard',
                'class': 'logging.FileHandler',
                'filename': str(LOG_FILE),
                'mode': 'a',
            },
            'error': {
                'level': 'ERROR',
                'formatter': 'standard',
                'class': 'logging.FileHandler',
                'filename': str(ERROR_LOG_FILE),
                'mode': 'a',
            },
            'console': {
                'level': 'INFO',
                'formatter': 'standard',
                'class': 'logging.StreamHandler',
                'stream': sys.stdout,
            },
        },
        'loggers': {
            'banking_app': {
                'handlers': ['default', 'error', 'console'],
                'level': LOG_LEVEL,
                'propagate': False
            }
        }
    }


def validate_config():
    """Validate configuration settings"""
    errors = []
    
    # Check required directories
    if not DATA_DIR.exists():
        errors.append(f"Data directory not found: {DATA_DIR}")
    
    if not LOGS_DIR.exists():
        errors.append(f"Logs directory not found: {LOGS_DIR}")
    
    # Check configuration values
    if WINDOW_MIN_WIDTH < 800:
        errors.append("Minimum window width too small")
    
    if WINDOW_MIN_HEIGHT < 600:
        errors.append("Minimum window height too small")
    
    if SESSION_TIMEOUT < 300:  # Less than 5 minutes
        errors.append("Session timeout too short")
    
    if MAX_LOGIN_ATTEMPTS < 3:
        errors.append("Max login attempts too low")
    
    return errors


def print_config():
    """Print current configuration"""
    print(f"=== {APP_NAME} Configuration ===")
    print(f"Version: {APP_VERSION}")
    print(f"Environment: {'Production' if IS_PRODUCTION else 'Development'}")
    print(f"Database: {DATABASE_PATH}")
    print(f"Logs: {LOGS_DIR}")
    print(f"Error Handling: {'Enabled' if ENABLE_ERROR_HANDLING else 'Disabled'}")
    print(f"Performance Monitoring: {'Enabled' if ENABLE_PERFORMANCE_MONITORING else 'Disabled'}")
    print(f"Animations: {'Enabled' if ENABLE_ANIMATIONS else 'Disabled'}")
    print("=" * 40)


if __name__ == "__main__":
    # Validate and print configuration
    errors = validate_config()
    if errors:
        print("Configuration Errors:")
        for error in errors:
            print(f"  - {error}")
        sys.exit(1)
    else:
        print("Configuration is valid!")
        print_config()
