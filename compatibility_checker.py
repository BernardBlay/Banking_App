"""
Group 12 Bank - Comprehensive Compatibility Checker
Checks for compatibility issues, missing dependencies, and code problems
"""

import sys
import os
import importlib
import traceback
from pathlib import Path
from typing import List, Dict, Any, Tuple
import subprocess
import json


class CompatibilityChecker:
    """Comprehensive compatibility and issue checker"""
    
    def __init__(self):
        self.issues = []
        self.warnings = []
        self.success_count = 0
        self.total_checks = 0
        self.project_root = Path(__file__).parent
        
    def add_issue(self, category: str, severity: str, message: str, file: str = None, line: int = None):
        """Add an issue to the report"""
        issue = {
            "category": category,
            "severity": severity,
            "message": message,
            "file": file,
            "line": line
        }
        
        if severity == "ERROR":
            self.issues.append(issue)
        else:
            self.warnings.append(issue)
    
    def add_success(self, message: str):
        """Add a successful check"""
        self.success_count += 1
        print(f"✅ {message}")
    
    def check_python_version(self):
        """Check Python version compatibility"""
        self.total_checks += 1
        print("\n🐍 Checking Python version...")
        
        version = sys.version_info
        if version.major < 3 or (version.major == 3 and version.minor < 8):
            self.add_issue("COMPATIBILITY", "ERROR", 
                         f"Python 3.8+ required, found {version.major}.{version.minor}.{version.micro}")
        else:
            self.add_success(f"Python {version.major}.{version.minor}.{version.micro} is compatible")
    
    def check_dependencies(self):
        """Check all required dependencies"""
        self.total_checks += 1
        print("\n📦 Checking dependencies...")
        
        required_packages = [
            "PyQt6",
            "pathlib",
            "json",
            "csv",
            "datetime",
            "typing",
            "logging",
            "sqlite3",
            "hashlib",
            "secrets",
            "re",
            "decimal"
        ]
        
        missing_packages = []
        
        for package in required_packages:
            try:
                if package == "PyQt6":
                    import PyQt6
                    self.add_success(f"{package} is available")
                elif package == "sqlite3":
                    import sqlite3
                    self.add_success(f"{package} is available")
                else:
                    importlib.import_module(package)
                    self.add_success(f"{package} is available")
            except ImportError:
                missing_packages.append(package)
                self.add_issue("DEPENDENCY", "ERROR", f"Missing required package: {package}")
        
        if not missing_packages:
            self.add_success("All required dependencies are available")
    
    def check_file_structure(self):
        """Check if all required files exist"""
        self.total_checks += 1
        print("\n📁 Checking file structure...")
        
        required_files = [
            "banking_app/__init__.py",
            "banking_app/gui/__init__.py",
            "banking_app/core/__init__.py",
            "banking_app/gui/app.py",
            "banking_app/gui/login_modern.py",
            "banking_app/gui/simple_components.py",
            "banking_app/gui/enhanced_components.py",
            "banking_app/core/auth/user_manager.py",
            "banking_app/core/utilities.py",
            "banking_app/core/utility_manager.py",
            "requirements.txt",
            "run.py"
        ]
        
        missing_files = []
        
        for file_path in required_files:
            full_path = self.project_root / file_path
            if full_path.exists():
                self.add_success(f"File exists: {file_path}")
            else:
                missing_files.append(file_path)
                self.add_issue("STRUCTURE", "ERROR", f"Missing required file: {file_path}")
        
        if not missing_files:
            self.add_success("All required files are present")
    
    def check_imports(self):
        """Check if all modules can be imported"""
        self.total_checks += 1
        print("\n📥 Checking imports...")
        
        modules_to_check = [
            ("banking_app.gui.app", "BankingApp"),
            ("banking_app.gui.simple_components", "SimpleCard"),
            ("banking_app.gui.enhanced_components", "EnhancedCard"),
            ("banking_app.core.utilities", "BankingUtils"),
            ("banking_app.core.utility_manager", "utility_manager"),
            ("banking_app.core.auth.user_manager", "UserManager"),
            ("banking_app.gui.design_system", "BankingColors")
        ]
        
        for module_name, class_name in modules_to_check:
            try:
                module = importlib.import_module(module_name)
                if hasattr(module, class_name):
                    self.add_success(f"Import successful: {module_name}.{class_name}")
                else:
                    self.add_issue("IMPORT", "ERROR", 
                                 f"Class {class_name} not found in {module_name}")
            except ImportError as e:
                self.add_issue("IMPORT", "ERROR", 
                             f"Failed to import {module_name}: {str(e)}")
            except Exception as e:
                self.add_issue("IMPORT", "ERROR", 
                             f"Error in {module_name}: {str(e)}")
    
    def check_syntax_errors(self):
        """Check for syntax errors in Python files"""
        self.total_checks += 1
        print("\n🔍 Checking for syntax errors...")
        
        python_files = list(self.project_root.rglob("*.py"))
        syntax_errors = []
        
        for py_file in python_files:
            # Skip __pycache__ and .venv directories
            if "__pycache__" in str(py_file) or ".venv" in str(py_file):
                continue
                
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    compile(f.read(), str(py_file), 'exec')
                self.add_success(f"Syntax OK: {py_file.relative_to(self.project_root)}")
            except SyntaxError as e:
                syntax_errors.append((py_file, e))
                self.add_issue("SYNTAX", "ERROR", 
                             f"Syntax error in {py_file.relative_to(self.project_root)}: {str(e)}",
                             str(py_file), e.lineno)
            except Exception as e:
                self.add_issue("SYNTAX", "WARNING", 
                             f"Could not check syntax for {py_file.relative_to(self.project_root)}: {str(e)}")
        
        if not syntax_errors:
            self.add_success("No syntax errors found")
    
    def check_pyqt_compatibility(self):
        """Check PyQt6 specific compatibility"""
        self.total_checks += 1
        print("\n🖥️ Checking PyQt6 compatibility...")
        
        try:
            from PyQt6.QtWidgets import QApplication
            from PyQt6.QtCore import Qt, pyqtSignal
            from PyQt6.QtGui import QFont
            
            # Test basic PyQt6 functionality
            app = QApplication([])
            
            # Test signal creation
            from PyQt6.QtCore import QObject
            
            class TestWidget(QObject):
                test_signal = pyqtSignal(str)
                
                def __init__(self):
                    super().__init__()
                    self.test_signal.connect(self._handle_signal)
                
                def _handle_signal(self, value):
                    pass
            
            test_widget = TestWidget()
            
            self.add_success("PyQt6 basic functionality works")
            
            # Clean up
            app.quit()
            
        except Exception as e:
            self.add_issue("PYQT", "ERROR", f"PyQt6 compatibility issue: {str(e)}")
    
    def check_gui_components(self):
        """Check GUI components for issues"""
        self.total_checks += 1
        print("\n🎨 Checking GUI components...")
        
        try:
            from PyQt6.QtWidgets import QApplication
            from banking_app.gui.simple_components import SimpleCard, SimpleButton
            from banking_app.gui.enhanced_components import EnhancedCard, EnhancedButton
            from banking_app.gui.design_system import BankingColors
            
            app = QApplication([])
            
            # Test SimpleCard
            simple_card = SimpleCard("Test", "Test subtitle")
            self.add_success("SimpleCard creates successfully")
            
            # Test SimpleButton
            simple_button = SimpleButton("Test", "primary")
            self.add_success("SimpleButton creates successfully")
            
            # Test EnhancedCard
            enhanced_card = EnhancedCard("Test", "Test subtitle")
            self.add_success("EnhancedCard creates successfully")
            
            # Test EnhancedButton
            enhanced_button = EnhancedButton("Test", button_type="primary")
            self.add_success("EnhancedButton creates successfully")
            
            # Test design system
            color = BankingColors.PRIMARY
            self.add_success("Design system colors accessible")
            
            app.quit()
            
        except Exception as e:
            self.add_issue("GUI", "ERROR", f"GUI component issue: {str(e)}")
            traceback.print_exc()
    
    def check_utility_manager(self):
        """Check utility manager functionality"""
        self.total_checks += 1
        print("\n🔧 Checking utility manager...")
        
        try:
            from banking_app.core.utility_manager import utility_manager
            from banking_app.core.utilities import BankingUtils
            
            # Test basic utility functions
            formatted_currency = BankingUtils.format_currency(1000.50)
            self.add_success(f"Currency formatting works: {formatted_currency}")
            
            # Test account number generation
            account_number = BankingUtils.generate_account_number("CHECKING")
            self.add_success(f"Account generation works: {account_number}")
            
            # Test validation
            is_valid_email = BankingUtils.validate_email("test@example.com")
            self.add_success(f"Email validation works: {is_valid_email}")
            
            # Test utility manager status
            status = utility_manager.get_utility_status()
            self.add_success("Utility manager status check works")
            
        except Exception as e:
            self.add_issue("UTILITIES", "ERROR", f"Utility manager issue: {str(e)}")
            traceback.print_exc()
    
    def check_database_compatibility(self):
        """Check database functionality"""
        self.total_checks += 1
        print("\n🗄️ Checking database compatibility...")
        
        try:
            import sqlite3
            import tempfile
            
            # Test SQLite functionality
            with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp:
                tmp_path = tmp.name
                
            try:
                conn = sqlite3.connect(tmp_path)
                cursor = conn.cursor()
                cursor.execute("CREATE TABLE test (id INTEGER, name TEXT)")
                cursor.execute("INSERT INTO test VALUES (1, 'test')")
                cursor.execute("SELECT * FROM test")
                result = cursor.fetchone()
                conn.close()
                
                if result and result[0] == 1:
                    self.add_success("SQLite database functionality works")
                else:
                    self.add_issue("DATABASE", "ERROR", "SQLite database test failed")
                
            finally:
                # Clean up with better error handling for Windows
                try:
                    if os.path.exists(tmp_path):
                        os.unlink(tmp_path)
                except (OSError, PermissionError):
                    # File might still be locked on Windows, that's okay for this test
                    pass
                
        except Exception as e:
            self.add_issue("DATABASE", "ERROR", f"Database compatibility issue: {str(e)}")
    
    def check_requirements_files(self):
        """Check requirements files"""
        self.total_checks += 1
        print("\n📋 Checking requirements files...")
        
        requirements_files = [
            "requirements.txt",
            "requirements_web.txt", 
            "requirements_mobile.txt"
        ]
        
        for req_file in requirements_files:
            req_path = self.project_root / req_file
            if req_path.exists():
                try:
                    with open(req_path, 'r') as f:
                        lines = f.readlines()
                    
                    valid_lines = [line.strip() for line in lines if line.strip() and not line.startswith('#')]
                    self.add_success(f"{req_file} exists with {len(valid_lines)} dependencies")
                    
                except Exception as e:
                    self.add_issue("REQUIREMENTS", "WARNING", f"Could not read {req_file}: {str(e)}")
            else:
                self.add_issue("REQUIREMENTS", "WARNING", f"Requirements file missing: {req_file}")
    
    def run_all_checks(self):
        """Run all compatibility checks"""
        print("🚀 Starting Comprehensive Compatibility Check")
        print("=" * 60)
        
        # Run all checks
        self.check_python_version()
        self.check_dependencies()
        self.check_file_structure()
        self.check_syntax_errors()
        self.check_pyqt_compatibility()
        self.check_imports()
        self.check_gui_components()
        self.check_utility_manager()
        self.check_database_compatibility()
        self.check_requirements_files()
        
        # Generate report
        self.generate_report()
    
    def generate_report(self):
        """Generate comprehensive compatibility report"""
        print("\n" + "=" * 60)
        print("📊 COMPATIBILITY CHECK REPORT")
        print("=" * 60)
        
        total_issues = len(self.issues) + len(self.warnings)
        
        print(f"✅ Successful Checks: {self.success_count}")
        print(f"⚠️  Warnings: {len(self.warnings)}")
        print(f"❌ Errors: {len(self.issues)}")
        print(f"📊 Total Checks: {self.total_checks}")
        
        if self.warnings:
            print(f"\n⚠️  WARNINGS ({len(self.warnings)}):")
            for warning in self.warnings:
                print(f"  [{warning['category']}] {warning['message']}")
                if warning.get('file'):
                    print(f"    File: {warning['file']}")
        
        if self.issues:
            print(f"\n❌ ERRORS ({len(self.issues)}):")
            for issue in self.issues:
                print(f"  [{issue['category']}] {issue['message']}")
                if issue.get('file'):
                    print(f"    File: {issue['file']}")
                    if issue.get('line'):
                        print(f"    Line: {issue['line']}")
        
        # Overall status
        if len(self.issues) == 0:
            print(f"\n🎉 COMPATIBILITY CHECK PASSED!")
            print("✅ Your banking app is ready for deployment!")
        else:
            print(f"\n⚠️  COMPATIBILITY CHECK FAILED")
            print(f"❌ Found {len(self.issues)} errors that need to be fixed")
        
        # Save detailed report
        self.save_detailed_report()
    
    def save_detailed_report(self):
        """Save detailed report to file"""
        report = {
            "timestamp": str(Path(__file__).stat().st_mtime),
            "success_count": self.success_count,
            "total_checks": self.total_checks,
            "warnings": self.warnings,
            "errors": self.issues,
            "overall_status": "PASSED" if len(self.issues) == 0 else "FAILED"
        }
        
        report_file = self.project_root / "compatibility_report.json"
        try:
            with open(report_file, 'w') as f:
                json.dump(report, f, indent=2)
            print(f"\n📄 Detailed report saved to: {report_file}")
        except Exception as e:
            print(f"\n⚠️  Could not save report: {e}")


def main():
    """Main function to run compatibility check"""
    checker = CompatibilityChecker()
    checker.run_all_checks()
    
    # Return exit code based on results
    if checker.issues:
        return 1  # Errors found
    else:
        return 0  # All checks passed


if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n👋 Compatibility check interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Compatibility check failed: {e}")
        traceback.print_exc()
        sys.exit(1)
