"""
Group 12 Bank - Comprehensive Demo
Showcases all UI components, utilities, and features in one place
"""

import sys
import os
from pathlib import Path
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QVBoxLayout, QWidget, QHBoxLayout, 
    QLabel, QTabWidget, QPushButton, QMessageBox
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from banking_app.gui.design_system import BankingColors, BankingFonts
from banking_app.gui.enhanced_components import (
    EnhancedCard, EnhancedButton, EnhancedInput, EnhancedComboBox,
    CalculatorWidget, NotificationWidget, UtilityDialog
)
from banking_app.gui.simple_components import (
    SimpleCard, SimpleButton, SimpleInput, SimpleProgressBar
)
from banking_app.core.utility_manager import utility_manager


class ComprehensiveDemo(QMainWindow):
    """Comprehensive demo showcasing all features"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Group 12 Bank - Comprehensive Demo")
        self.setGeometry(100, 100, 1400, 900)
        self._setup_ui()
        self._setup_demo_features()
    
    def _setup_ui(self):
        """Setup the comprehensive demo UI"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # Header
        header = QLabel("Group 12 Bank - Comprehensive Demo")
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header.setFont(QFont(BankingFonts.FAMILY_PRIMARY, 32, QFont.Weight.Bold))
        header.setStyleSheet(f"""
            QLabel {{
                color: {BankingColors.PRIMARY};
                background: transparent;
                padding: 20px;
                border-bottom: 3px solid {BankingColors.PRIMARY};
                margin-bottom: 10px;
            }}
        """)
        main_layout.addWidget(header)
        
        # Tab widget for different demo sections
        self.tab_widget = QTabWidget()
        self.tab_widget.setStyleSheet(f"""
            QTabWidget::pane {{
                border: 2px solid {BankingColors.BORDER};
                border-radius: 8px;
                background-color: {BankingColors.SURFACE};
            }}
            QTabBar::tab {{
                background-color: {BankingColors.BACKGROUND};
                border: 1px solid {BankingColors.BORDER};
                padding: 12px 24px;
                margin: 2px;
                border-radius: 6px;
                font-weight: 600;
            }}
            QTabBar::tab:selected {{
                background-color: {BankingColors.PRIMARY};
                color: white;
            }}
            QTabBar::tab:hover {{
                background-color: {BankingColors.PRIMARY_LIGHT};
                color: white;
            }}
        """)
        
        # Create demo tabs
        self._create_ui_components_tab()
        self._create_utilities_tab()
        self._create_calculator_tab()
        self._create_notifications_tab()
        
        main_layout.addWidget(self.tab_widget)
        
        # Footer with action buttons
        footer_layout = QHBoxLayout()
        
        self.launch_app_button = EnhancedButton("Launch Banking App", button_type="primary")
        self.launch_app_button.clicked.connect(self._launch_banking_app)
        footer_layout.addWidget(self.launch_app_button)
        
        footer_layout.addStretch()
        
        self.reset_demo_button = EnhancedButton("Reset Demo", button_type="secondary")
        self.reset_demo_button.clicked.connect(self._reset_demo)
        footer_layout.addWidget(self.reset_demo_button)
        
        main_layout.addLayout(footer_layout)
        
        # Set main window styling
        self.setStyleSheet(f"""
            QMainWindow {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {BankingColors.BACKGROUND_LIGHT},
                    stop:1 #ffffff);
            }}
        """)
    
    def _create_ui_components_tab(self):
        """Create UI components demonstration tab"""
        ui_tab = QWidget()
        layout = QVBoxLayout(ui_tab)
        
        # Enhanced Components Section
        enhanced_section = EnhancedCard("Enhanced Components", "Modern UI components with advanced features")
        
        enhanced_layout = QHBoxLayout()
        
        # Left column - Enhanced components
        left_col = QVBoxLayout()
        
        # Enhanced inputs
        self.enhanced_name_input = EnhancedInput("Enter your name", "name")
        self.enhanced_email_input = EnhancedInput("Enter email", "email")
        self.enhanced_amount_input = EnhancedInput("Enter amount", "amount")
        
        left_col.addWidget(QLabel("Enhanced Input Fields:"))
        left_col.addWidget(self.enhanced_name_input)
        left_col.addWidget(self.enhanced_email_input)
        left_col.addWidget(self.enhanced_amount_input)
        
        # Enhanced buttons
        self.enhanced_primary_btn = EnhancedButton("Primary Action", button_type="primary")
        self.enhanced_secondary_btn = EnhancedButton("Secondary Action", button_type="secondary")
        self.enhanced_danger_btn = EnhancedButton("Danger Action", button_type="danger")
        
        left_col.addWidget(QLabel("Enhanced Buttons:"))
        left_col.addWidget(self.enhanced_primary_btn)
        left_col.addWidget(self.enhanced_secondary_btn)
        left_col.addWidget(self.enhanced_danger_btn)
        
        # Right column - Simple components
        right_col = QVBoxLayout()
        
        self.simple_name_input = SimpleInput("Enter your name", "Name")
        self.simple_email_input = SimpleInput("Enter email", "Email")
        self.simple_amount_input = SimpleInput("Enter amount", "Amount")
        
        right_col.addWidget(QLabel("Simple Input Fields:"))
        right_col.addWidget(self.simple_name_input)
        right_col.addWidget(self.simple_email_input)
        right_col.addWidget(self.simple_amount_input)
        
        # Simple buttons
        self.simple_primary_btn = SimpleButton("Primary Action", "primary")
        self.simple_secondary_btn = SimpleButton("Secondary Action", "secondary")
        
        right_col.addWidget(QLabel("Simple Buttons:"))
        right_col.addWidget(self.simple_primary_btn)
        right_col.addWidget(self.simple_secondary_btn)
        
        enhanced_layout.addLayout(left_col)
        enhanced_layout.addLayout(right_col)
        
        enhanced_section.add_layout(enhanced_layout)
        layout.addWidget(enhanced_section)
        
        # Progress bar demo
        progress_section = EnhancedCard("Progress Indicators", "Different progress bar styles")
        progress_layout = QVBoxLayout()
        
        self.enhanced_progress = SimpleProgressBar(0)
        self.simple_progress = SimpleProgressBar(0)
        
        progress_layout.addWidget(QLabel("Enhanced Progress Bar:"))
        progress_layout.addWidget(self.enhanced_progress)
        progress_layout.addWidget(QLabel("Simple Progress Bar:"))
        progress_layout.addWidget(self.simple_progress)
        
        progress_section.add_layout(progress_layout)
        layout.addWidget(progress_section)
        
        self.tab_widget.addTab(ui_tab, "UI Components")
    
    def _create_utilities_tab(self):
        """Create utilities demonstration tab"""
        utils_tab = QWidget()
        layout = QVBoxLayout(utils_tab)
        
        # Currency formatting demo
        currency_section = EnhancedCard("Currency Utilities", "Format and validate currency amounts")
        currency_layout = QVBoxLayout()
        
        self.currency_input = EnhancedInput("Enter amount to format", "amount")
        self.currency_result = QLabel("Formatted: $0.00")
        self.format_button = EnhancedButton("Format Currency", button_type="primary")
        
        self.format_button.clicked.connect(self._demo_currency_formatting)
        
        currency_layout.addWidget(self.currency_input)
        currency_layout.addWidget(self.format_button)
        currency_layout.addWidget(self.currency_result)
        
        currency_section.add_layout(currency_layout)
        layout.addWidget(currency_section)
        
        # Account number generation demo
        account_section = EnhancedCard("Account Utilities", "Generate and validate account numbers")
        account_layout = QVBoxLayout()
        
        self.account_type_combo = EnhancedComboBox(["CHECKING", "SAVINGS", "CREDIT", "BUSINESS"])
        self.generate_account_btn = EnhancedButton("Generate Account Number", button_type="primary")
        self.account_result = QLabel("Generated: Not generated yet")
        
        self.generate_account_btn.clicked.connect(self._demo_account_generation)
        
        account_layout.addWidget(QLabel("Account Type:"))
        account_layout.addWidget(self.account_type_combo)
        account_layout.addWidget(self.generate_account_btn)
        account_layout.addWidget(self.account_result)
        
        account_section.add_layout(account_layout)
        layout.addWidget(account_section)
        
        # Validation demo
        validation_section = EnhancedCard("Input Validation", "Validate various input types")
        validation_layout = QVBoxLayout()
        
        self.validation_email = EnhancedInput("Enter email", "email")
        self.validation_phone = EnhancedInput("Enter phone", "phone")
        self.validation_name = EnhancedInput("Enter name", "name")
        self.validate_button = EnhancedButton("Validate All", button_type="primary")
        self.validation_result = QLabel("Validation: Not validated yet")
        
        self.validate_button.clicked.connect(self._demo_validation)
        
        validation_layout.addWidget(QLabel("Email:"))
        validation_layout.addWidget(self.validation_email)
        validation_layout.addWidget(QLabel("Phone:"))
        validation_layout.addWidget(self.validation_phone)
        validation_layout.addWidget(QLabel("Name:"))
        validation_layout.addWidget(self.validation_name)
        validation_layout.addWidget(self.validate_button)
        validation_layout.addWidget(self.validation_result)
        
        validation_section.add_layout(validation_layout)
        layout.addWidget(validation_section)
        
        self.tab_widget.addTab(utils_tab, "Utilities")
    
    def _create_calculator_tab(self):
        """Create calculator demonstration tab"""
        calc_tab = QWidget()
        layout = QVBoxLayout(calc_tab)
        
        calc_section = EnhancedCard("Built-in Calculator", "Integrated calculator for financial calculations")
        
        self.calculator = CalculatorWidget()
        self.calculator.calculation_completed.connect(self._on_calculation_completed)
        
        calc_section.add_widget(self.calculator)
        layout.addWidget(calc_section)
        
        # Calculation result display
        result_section = EnhancedCard("Calculation Results", "Results from calculator operations")
        result_layout = QVBoxLayout()
        
        self.calc_result_label = QLabel("Last calculation result will appear here")
        self.calc_result_label.setStyleSheet(f"""
            QLabel {{
                background-color: {BankingColors.BACKGROUND};
                border: 2px solid {BankingColors.BORDER};
                border-radius: 8px;
                padding: 20px;
                font-size: 18px;
                font-weight: bold;
                color: {BankingColors.PRIMARY};
            }}
        """)
        
        result_layout.addWidget(self.calc_result_label)
        result_section.add_layout(result_layout)
        layout.addWidget(result_section)
        
        self.tab_widget.addTab(calc_tab, "Calculator")
    
    def _create_notifications_tab(self):
        """Create notifications demonstration tab"""
        notif_tab = QWidget()
        layout = QVBoxLayout(notif_tab)
        
        # Notification controls
        controls_section = EnhancedCard("Notification Controls", "Test different notification types")
        controls_layout = QHBoxLayout()
        
        self.success_notif_btn = EnhancedButton("Success", button_type="primary")
        self.error_notif_btn = EnhancedButton("Error", button_type="danger")
        self.warning_notif_btn = EnhancedButton("Warning", button_type="secondary")
        self.info_notif_btn = EnhancedButton("Info", button_type="secondary")
        
        self.success_notif_btn.clicked.connect(lambda: self._show_notification("success", "Operation completed successfully!"))
        self.error_notif_btn.clicked.connect(lambda: self._show_notification("error", "An error occurred during the operation."))
        self.warning_notif_btn.clicked.connect(lambda: self._show_notification("warning", "Please verify your information before proceeding."))
        self.info_notif_btn.clicked.connect(lambda: self._show_notification("info", "This is an informational message."))
        
        controls_layout.addWidget(self.success_notif_btn)
        controls_layout.addWidget(self.error_notif_btn)
        controls_layout.addWidget(self.warning_notif_btn)
        controls_layout.addWidget(self.info_notif_btn)
        
        controls_section.add_layout(controls_layout)
        layout.addWidget(controls_section)
        
        # Notification display area
        notif_display_section = EnhancedCard("Notification Display", "Notifications will appear here")
        self.notification_layout = QVBoxLayout()
        notif_display_section.add_layout(self.notification_layout)
        layout.addWidget(notif_display_section)
        
        layout.addStretch()
        
        self.tab_widget.addTab(notif_tab, "Notifications")
    
    def _setup_demo_features(self):
        """Setup demo features and timers"""
        # Progress bar animation
        self.progress_timer = QTimer()
        self.progress_timer.timeout.connect(self._update_progress_bars)
        self.progress_value = 0
        self.progress_direction = 1
        self.progress_timer.start(100)
        
        # Connect utility manager callbacks
        utility_manager.register_callback("currency_formatted", self._on_currency_formatted)
        utility_manager.register_callback("account_number_generated", self._on_account_generated)
        utility_manager.register_callback("input_validated", self._on_input_validated)
    
    def _update_progress_bars(self):
        """Update progress bars for demo"""
        self.progress_value += self.progress_direction * 2
        
        if self.progress_value >= 100:
            self.progress_direction = -1
        elif self.progress_value <= 0:
            self.progress_direction = 1
        
        self.enhanced_progress.set_value(self.progress_value)
        self.simple_progress.set_value(self.progress_value)
    
    def _demo_currency_formatting(self):
        """Demo currency formatting"""
        try:
            amount = self.currency_input.get_validated_value()
            formatted = utility_manager.format_currency(amount)
            self.currency_result.setText(f"Formatted: {formatted}")
        except Exception as e:
            self.currency_result.setText(f"Error: {str(e)}")
    
    def _demo_account_generation(self):
        """Demo account number generation"""
        try:
            account_type = self.account_type_combo.currentText()
            account_number = utility_manager.generate_account_number_with_validation(account_type)
            self.account_result.setText(f"Generated: {account_number}")
        except Exception as e:
            self.account_result.setText(f"Error: {str(e)}")
    
    def _demo_validation(self):
        """Demo input validation"""
        try:
            input_data = {
                "email": self.validation_email.text(),
                "phone": self.validation_phone.text(),
                "name": self.validation_name.text()
            }
            
            validation_result = utility_manager.validate_user_input_comprehensive(input_data)
            
            if validation_result["all_valid"]:
                self.validation_result.setText("✅ All inputs are valid!")
                self.validation_result.setStyleSheet(f"color: {BankingColors.SUCCESS}; font-weight: bold;")
            else:
                self.validation_result.setText("❌ Some inputs are invalid. Check individual fields.")
                self.validation_result.setStyleSheet(f"color: {BankingColors.ERROR}; font-weight: bold;")
        except Exception as e:
            self.validation_result.setText(f"Error: {str(e)}")
    
    def _on_calculation_completed(self, result):
        """Handle calculator calculation completion"""
        self.calc_result_label.setText(f"Result: {result}")
    
    def _show_notification(self, notification_type, message):
        """Show a notification"""
        notification = NotificationWidget(message, notification_type)
        self.notification_layout.addWidget(notification)
        
        # Auto-remove after 5 seconds
        QTimer.singleShot(5000, lambda: self._remove_notification(notification))
    
    def _remove_notification(self, notification):
        """Remove a notification"""
        if notification.parent():
            self.notification_layout.removeWidget(notification)
            notification.deleteLater()
    
    def _on_currency_formatted(self, data):
        """Handle currency formatting callback"""
        print(f"Currency formatted: {data}")
    
    def _on_account_generated(self, data):
        """Handle account generation callback"""
        print(f"Account generated: {data}")
    
    def _on_input_validated(self, data):
        """Handle input validation callback"""
        print(f"Input validated: {data}")
    
    def _launch_banking_app(self):
        """Launch the main banking application"""
        try:
            # Import and launch the main app
            from banking_app.gui.app import run_app
            self.close()
            run_app()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to launch banking app: {e}")
    
    def _reset_demo(self):
        """Reset demo to initial state"""
        # Reset progress bars
        self.progress_value = 0
        self.progress_direction = 1
        
        # Clear inputs
        self.currency_input.clear()
        self.validation_email.clear()
        self.validation_phone.clear()
        self.validation_name.clear()
        
        # Clear results
        self.currency_result.setText("Formatted: $0.00")
        self.account_result.setText("Generated: Not generated yet")
        self.validation_result.setText("Validation: Not validated yet")
        self.calc_result_label.setText("Last calculation result will appear here")
        
        # Clear notifications
        while self.notification_layout.count():
            child = self.notification_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()


def main():
    """Main function to run the comprehensive demo"""
    app = QApplication(sys.argv)
    
    # Set application-wide font
    app.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_BODY))
    
    # Set application metadata
    app.setApplicationName("Group 12 Bank Demo")
    app.setApplicationDisplayName("Group 12 Bank - Comprehensive Demo")
    app.setApplicationVersion("1.0")
    app.setOrganizationName("Group 12 Bank Ghana")
    
    # Create and show demo window
    demo = ComprehensiveDemo()
    demo.show()
    
    print("🎨 Group 12 Bank - Comprehensive Demo")
    print("=" * 50)
    print("✨ Features demonstrated:")
    print("  • Enhanced UI components")
    print("  • Simple UI components")
    print("  • Banking utilities")
    print("  • Built-in calculator")
    print("  • Notification system")
    print("  • Input validation")
    print("  • Currency formatting")
    print("  • Account number generation")
    print()
    print("🚀 Click 'Launch Banking App' to start the full application")
    
    return app.exec()


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n👋 Demo closed by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
