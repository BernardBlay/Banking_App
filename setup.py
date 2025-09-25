#!/usr/bin/env python3
"""
Setup script for the Banking Application.
This script handles installation, configuration, and initial setup.
"""

import os
import sys
import subprocess
import json
from pathlib import Path


def run_command(command, description):
    """Run a command and handle errors."""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully.")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        if e.stdout:
            print(f"Output: {e.stdout}")
        if e.stderr:
            print(f"Error: {e.stderr}")
        return False


def check_python_version():
    """Check if Python version is compatible."""
    print("🐍 Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required.")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible.")
    return True


def create_virtual_environment():
    """Create virtual environment."""
    venv_path = Path(".venv")
    if venv_path.exists():
        print("✅ Virtual environment already exists.")
        return True
    
    return run_command("python -m venv .venv", "Creating virtual environment")


def install_dependencies():
    """Install required dependencies."""
    # Determine the correct pip command based on OS
    if os.name == 'nt':  # Windows
        pip_cmd = ".venv\\Scripts\\pip"
    else:  # Unix/Linux/Mac
        pip_cmd = ".venv/bin/pip"
    
    return run_command(f"{pip_cmd} install -r requirements.txt", "Installing dependencies")


def create_config_file():
    """Create configuration file if it doesn't exist."""
    config_path = Path("config.json")
    if config_path.exists():
        print("✅ Configuration file already exists.")
        return True
    
    print("📝 Creating configuration file...")
    
    default_config = {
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
    
    try:
        with open(config_path, 'w') as f:
            json.dump(default_config, f, indent=2)
        print("✅ Configuration file created successfully.")
        return True
    except Exception as e:
        print(f"❌ Failed to create configuration file: {e}")
        return False


def run_tests():
    """Run the test suite."""
    # Determine the correct python command based on OS
    if os.name == 'nt':  # Windows
        python_cmd = ".venv\\Scripts\\python"
    else:  # Unix/Linux/Mac
        python_cmd = ".venv/bin/python"
    
    return run_command(f"{python_cmd} -m pytest tests/ -v", "Running tests")


def main():
    """Main setup function."""
    print("🏦 Banking Application Setup")
    print("=" * 40)
    print()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    print()
    
    # Create virtual environment
    if not create_virtual_environment():
        sys.exit(1)
    print()
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    print()
    
    # Create configuration file
    if not create_config_file():
        sys.exit(1)
    print()
    
    # Run tests (optional)
    print("🧪 Running tests...")
    if run_tests():
        print("✅ All tests passed!")
    else:
        print("⚠️  Some tests failed, but setup can continue.")
    print()
    
    print("=" * 40)
    print("🎉 Setup completed successfully!")
    print()
    print("Next steps:")
    print("1. Activate the virtual environment:")
    if os.name == 'nt':  # Windows
        print("   .venv\\Scripts\\activate")
    else:  # Unix/Linux/Mac
        print("   source .venv/bin/activate")
    print()
    print("2. Run the application:")
    print("   python run.py")
    print()
    print("3. (Optional) Migrate existing data:")
    print("   python migrate_data.py")
    print()
    print("4. (Optional) Configure API keys in config.json for currency exchange")
    print()
    print("Enjoy your enhanced banking application! 🚀")


if __name__ == "__main__":
    main()
