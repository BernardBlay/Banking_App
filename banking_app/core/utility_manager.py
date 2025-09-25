"""
Group 12 Bank - Utility Manager
Centralized utility management system
"""

import os
import json
import csv
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Union, Callable
from pathlib import Path
import logging

from .utilities import BankingUtils, DataUtils, ValidationUtils, SecurityUtils
from .exceptions.banking_exceptions import BankingException


class UtilityManager:
    """Centralized utility management system"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._setup_directories()
        self._initialize_utilities()
    
    def _setup_directories(self):
        """Setup required directories"""
        self.base_dir = Path("banking_data")
        self.backup_dir = self.base_dir / "backups"
        self.exports_dir = self.base_dir / "exports"
        self.temp_dir = self.base_dir / "temp"
        
        for directory in [self.base_dir, self.backup_dir, self.exports_dir, self.temp_dir]:
            directory.mkdir(exist_ok=True)
    
    def _initialize_utilities(self):
        """Initialize utility instances"""
        self.banking_utils = BankingUtils()
        self.data_utils = DataUtils()
        self.validation_utils = ValidationUtils()
        self.security_utils = SecurityUtils()
        
        # Utility registry for custom utilities
        self._custom_utilities = {}
        self._utility_callbacks = {}
    
    def register_custom_utility(self, name: str, utility_class: Any, **kwargs):
        """Register custom utility"""
        try:
            self._custom_utilities[name] = utility_class(**kwargs)
            self.logger.info(f"Registered custom utility: {name}")
        except Exception as e:
            self.logger.error(f"Failed to register utility {name}: {e}")
    
    def register_callback(self, event: str, callback: Callable):
        """Register callback for utility events"""
        if event not in self._utility_callbacks:
            self._utility_callbacks[event] = []
        self._utility_callbacks[event].append(callback)
    
    def _trigger_callback(self, event: str, data: Any = None):
        """Trigger registered callbacks"""
        if event in self._utility_callbacks:
            for callback in self._utility_callbacks[event]:
                try:
                    callback(data)
                except Exception as e:
                    self.logger.error(f"Callback error for {event}: {e}")
    
    # Currency and Financial Utilities
    def format_currency(self, amount: float, currency: str = "USD") -> str:
        """Format currency with callback support"""
        result = BankingUtils.format_currency(amount, currency)
        self._trigger_callback("currency_formatted", {"amount": amount, "currency": currency, "result": result})
        return result
    
    def validate_and_convert_amount(self, amount: Union[str, float, int]) -> float:
        """Validate and convert amount with error handling"""
        try:
            result = BankingUtils.validate_amount(amount)
            self._trigger_callback("amount_validated", {"input": amount, "result": result})
            return result
        except ValueError as e:
            self.logger.error(f"Amount validation failed: {e}")
            self._trigger_callback("validation_failed", {"type": "amount", "error": str(e)})
            raise
    
    def calculate_interest_comprehensive(self, principal: float, rate: float, 
                                       time_days: int, compound_frequency: str = "daily") -> Dict[str, float]:
        """Calculate comprehensive interest details"""
        try:
            interest = BankingUtils.calculate_interest(principal, rate, time_days, compound_frequency)
            total_amount = principal + interest
            
            result = {
                "principal": principal,
                "interest": interest,
                "total_amount": total_amount,
                "rate": rate,
                "time_days": time_days,
                "compound_frequency": compound_frequency
            }
            
            self._trigger_callback("interest_calculated", result)
            return result
        except Exception as e:
            self.logger.error(f"Interest calculation failed: {e}")
            raise
    
    # Account and Transaction Utilities
    def generate_account_number_with_validation(self, account_type: str = "CHECKING") -> str:
        """Generate account number with validation"""
        account_number = BankingUtils.generate_account_number(account_type)
        
        # Validate generated number
        if not BankingUtils.validate_account_number(account_number):
            raise BankingException("Failed to generate valid account number")
        
        self._trigger_callback("account_number_generated", {
            "account_type": account_type,
            "account_number": account_number
        })
        
        return account_number
    
    def generate_transaction_id_with_metadata(self, transaction_type: str = "TRANSACTION") -> Dict[str, str]:
        """Generate transaction ID with metadata"""
        transaction_id = BankingUtils.generate_transaction_id()
        timestamp = datetime.now().isoformat()
        
        result = {
            "transaction_id": transaction_id,
            "transaction_type": transaction_type,
            "timestamp": timestamp,
            "generated_by": "utility_manager"
        }
        
        self._trigger_callback("transaction_id_generated", result)
        return result
    
    # Validation Utilities
    def validate_user_input_comprehensive(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Comprehensive user input validation"""
        validation_results = {}
        
        for field, value in input_data.items():
            try:
                if field == "email":
                    validation_results[field] = {
                        "valid": BankingUtils.validate_email(value),
                        "formatted": value.lower().strip()
                    }
                elif field == "phone":
                    validation_results[field] = {
                        "valid": BankingUtils.validate_phone(value),
                        "formatted": BankingUtils.format_phone(value)
                    }
                elif field == "name":
                    validation_results[field] = {
                        "valid": ValidationUtils.validate_name(value),
                        "formatted": ValidationUtils.sanitize_input(value)
                    }
                elif field == "amount":
                    try:
                        validated_amount = BankingUtils.validate_amount(value)
                        validation_results[field] = {
                            "valid": True,
                            "value": validated_amount,
                            "formatted": BankingUtils.format_currency(validated_amount)
                        }
                    except ValueError:
                        validation_results[field] = {"valid": False, "error": "Invalid amount"}
                elif field == "date_of_birth":
                    validation_results[field] = {
                        "valid": ValidationUtils.validate_date_of_birth(value),
                        "age": BankingUtils.calculate_age(value) if ValidationUtils.validate_date_of_birth(value) else 0
                    }
                elif field == "account_number":
                    validation_results[field] = {
                        "valid": BankingUtils.validate_account_number(value),
                        "masked": BankingUtils.mask_account_number(value)
                    }
                else:
                    validation_results[field] = {
                        "valid": len(str(value).strip()) > 0,
                        "formatted": ValidationUtils.sanitize_input(str(value))
                    }
            except Exception as e:
                validation_results[field] = {"valid": False, "error": str(e)}
        
        # Check overall validation status
        all_valid = all(result.get("valid", False) for result in validation_results.values())
        
        result = {
            "all_valid": all_valid,
            "fields": validation_results,
            "timestamp": datetime.now().isoformat()
        }
        
        self._trigger_callback("input_validated", result)
        return result
    
    # Security Utilities
    def generate_secure_credentials(self, username: str) -> Dict[str, str]:
        """Generate secure credentials for user"""
        try:
            password = BankingUtils.generate_secure_password()
            hash_info = BankingUtils.hash_password(password)
            session_token = SecurityUtils.generate_session_token()
            api_key = SecurityUtils.generate_api_key()
            
            result = {
                "username": username,
                "password": password,
                "password_hash": hash_info["hash"],
                "password_salt": hash_info["salt"],
                "session_token": session_token,
                "api_key": api_key,
                "generated_at": datetime.now().isoformat()
            }
            
            self._trigger_callback("credentials_generated", result)
            return result
        except Exception as e:
            self.logger.error(f"Failed to generate credentials: {e}")
            raise
    
    def verify_security_tokens(self, session_token: str = None, api_key: str = None) -> Dict[str, bool]:
        """Verify security tokens"""
        results = {}
        
        if session_token:
            results["session_token_valid"] = SecurityUtils.validate_session_token(session_token)
        
        if api_key:
            results["api_key_valid"] = SecurityUtils.validate_api_key(api_key)
        
        self._trigger_callback("tokens_verified", results)
        return results
    
    # Data Management Utilities
    def export_data_comprehensive(self, data: Dict[str, Any], 
                                 export_format: str = "json",
                                 include_metadata: bool = True) -> str:
        """Export data in multiple formats with metadata"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            if include_metadata:
                export_data = {
                    "metadata": {
                        "export_timestamp": datetime.now().isoformat(),
                        "export_format": export_format,
                        "data_version": "1.0",
                        "total_records": len(data.get("records", [])) if isinstance(data, dict) else len(data)
                    },
                    "data": data
                }
            else:
                export_data = data
            
            if export_format == "json":
                filename = self.exports_dir / f"export_{timestamp}.json"
                success = DataUtils.save_json(export_data, str(filename))
            elif export_format == "csv" and "records" in export_data:
                filename = self.exports_dir / f"export_{timestamp}.csv"
                success = BankingUtils.export_transactions_to_csv(
                    export_data["data"]["records"], str(filename)
                )
            else:
                raise ValueError(f"Unsupported export format: {export_format}")
            
            if success:
                result = {
                    "filename": str(filename),
                    "format": export_format,
                    "size_bytes": os.path.getsize(filename),
                    "export_timestamp": timestamp
                }
                self._trigger_callback("data_exported", result)
                return str(filename)
            else:
                raise Exception("Export failed")
                
        except Exception as e:
            self.logger.error(f"Data export failed: {e}")
            raise
    
    def import_data_with_validation(self, filename: str) -> Dict[str, Any]:
        """Import data with validation"""
        try:
            if not os.path.exists(filename):
                raise FileNotFoundError(f"File not found: {filename}")
            
            if filename.endswith('.json'):
                data = DataUtils.load_json(filename)
            elif filename.endswith('.csv'):
                data = {"records": BankingUtils.import_transactions_from_csv(filename)}
            else:
                raise ValueError("Unsupported file format")
            
            # Validate imported data
            validation_result = self._validate_imported_data(data)
            
            result = {
                "data": data,
                "validation": validation_result,
                "import_timestamp": datetime.now().isoformat(),
                "filename": filename
            }
            
            self._trigger_callback("data_imported", result)
            return result
            
        except Exception as e:
            self.logger.error(f"Data import failed: {e}")
            raise
    
    def _validate_imported_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Validate imported data structure"""
        validation = {
            "valid": True,
            "errors": [],
            "warnings": []
        }
        
        if isinstance(data, dict):
            if "records" in data:
                records = data["records"]
                if not isinstance(records, list):
                    validation["errors"].append("Records must be a list")
                    validation["valid"] = False
                else:
                    for i, record in enumerate(records):
                        if not isinstance(record, dict):
                            validation["errors"].append(f"Record {i} must be a dictionary")
                            validation["valid"] = False
        else:
            validation["errors"].append("Data must be a dictionary")
            validation["valid"] = False
        
        return validation
    
    # Backup and Recovery Utilities
    def create_system_backup(self, description: str = "") -> str:
        """Create comprehensive system backup"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_data = {
                "backup_info": {
                    "timestamp": datetime.now().isoformat(),
                    "description": description,
                    "version": "1.0"
                },
                "system_data": self._collect_system_data(),
                "utility_config": self._get_utility_config()
            }
            
            backup_file = DataUtils.backup_data(backup_data, str(self.backup_dir))
            
            if backup_file:
                result = {
                    "backup_file": backup_file,
                    "description": description,
                    "size_bytes": os.path.getsize(backup_file),
                    "timestamp": timestamp
                }
                self._trigger_callback("backup_created", result)
                return backup_file
            else:
                raise Exception("Backup creation failed")
                
        except Exception as e:
            self.logger.error(f"Backup creation failed: {e}")
            raise
    
    def _collect_system_data(self) -> Dict[str, Any]:
        """Collect system data for backup"""
        return {
            "directories": {
                "base_dir": str(self.base_dir),
                "backup_dir": str(self.backup_dir),
                "exports_dir": str(self.exports_dir),
                "temp_dir": str(self.temp_dir)
            },
            "custom_utilities": list(self._custom_utilities.keys()),
            "registered_callbacks": {event: len(callbacks) for event, callbacks in self._utility_callbacks.items()}
        }
    
    def _get_utility_config(self) -> Dict[str, Any]:
        """Get utility configuration"""
        return {
            "banking_utils_available": hasattr(self, 'banking_utils'),
            "data_utils_available": hasattr(self, 'data_utils'),
            "validation_utils_available": hasattr(self, 'validation_utils'),
            "security_utils_available": hasattr(self, 'security_utils')
        }
    
    # Utility Status and Health Check
    def get_utility_status(self) -> Dict[str, Any]:
        """Get comprehensive utility status"""
        return {
            "timestamp": datetime.now().isoformat(),
            "utilities": {
                "banking_utils": "active" if hasattr(self, 'banking_utils') else "inactive",
                "data_utils": "active" if hasattr(self, 'data_utils') else "inactive",
                "validation_utils": "active" if hasattr(self, 'validation_utils') else "inactive",
                "security_utils": "active" if hasattr(self, 'security_utils') else "inactive"
            },
            "directories": {
                "base_dir_exists": self.base_dir.exists(),
                "backup_dir_exists": self.backup_dir.exists(),
                "exports_dir_exists": self.exports_dir.exists(),
                "temp_dir_exists": self.temp_dir.exists()
            },
            "custom_utilities": len(self._custom_utilities),
            "registered_callbacks": sum(len(callbacks) for callbacks in self._utility_callbacks.values()),
            "disk_usage": self._get_disk_usage()
        }
    
    def _get_disk_usage(self) -> Dict[str, Any]:
        """Get disk usage information"""
        try:
            total_size = 0
            file_count = 0
            
            for directory in [self.base_dir, self.backup_dir, self.exports_dir, self.temp_dir]:
                if directory.exists():
                    for file_path in directory.rglob("*"):
                        if file_path.is_file():
                            total_size += file_path.stat().st_size
                            file_count += 1
            
            return {
                "total_size_bytes": total_size,
                "total_size_mb": round(total_size / (1024 * 1024), 2),
                "file_count": file_count
            }
        except Exception:
            return {"error": "Unable to calculate disk usage"}
    
    # Cleanup Utilities
    def cleanup_temp_files(self, older_than_days: int = 7) -> Dict[str, Any]:
        """Clean up temporary files older than specified days"""
        try:
            cutoff_date = datetime.now() - timedelta(days=older_than_days)
            cleaned_files = []
            total_size_freed = 0
            
            for file_path in self.temp_dir.rglob("*"):
                if file_path.is_file():
                    file_time = datetime.fromtimestamp(file_path.stat().st_mtime)
                    if file_time < cutoff_date:
                        file_size = file_path.stat().st_size
                        file_path.unlink()
                        cleaned_files.append(str(file_path))
                        total_size_freed += file_size
            
            result = {
                "cleaned_files": len(cleaned_files),
                "size_freed_bytes": total_size_freed,
                "size_freed_mb": round(total_size_freed / (1024 * 1024), 2),
                "cutoff_date": cutoff_date.isoformat()
            }
            
            self._trigger_callback("cleanup_completed", result)
            return result
            
        except Exception as e:
            self.logger.error(f"Cleanup failed: {e}")
            raise


# Global utility manager instance
utility_manager = UtilityManager()

