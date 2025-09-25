from PyQt6.QtWidgets import QApplication, QMainWindow, QTabWidget, QStackedWidget, QVBoxLayout, QWidget, QHBoxLayout, QLabel, QPushButton, QScrollArea
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QPalette, QColor
import sys
import os
from .login_modern import ModernLoginWindow as LoginWindow
from .dashboard import DashboardTab
from .atm import ATMTab
from .online import OnlineBankingTab
from .loans import LoansTab
from .transfers import TransfersTab
from .security import SecurityTab
from .design_system import (BankingColors, BankingFonts, ProfessionalButton, 
                           ProfessionalLabel, get_main_window_style, get_global_stylesheet,
                           get_tab_widget_style, get_header_style, get_footer_style)
from banking_app.core.auth.user_manager import User

# Import error handling and performance modules
try:
    from ..core.error_handler import handle_error, log_info
    from ..core.performance import optimize_application, start_performance_monitoring
    ERROR_HANDLING_AVAILABLE = True
except ImportError:
    ERROR_HANDLING_AVAILABLE = False
    def handle_error(*args, **kwargs): pass
    def log_info(*args, **kwargs): pass
    def optimize_application(): pass
    def start_performance_monitoring(): pass


class BankingApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_user = None
        
        # Initialize error handling and performance monitoring
        if ERROR_HANDLING_AVAILABLE:
            start_performance_monitoring()
            optimize_application()
            log_info("Banking application starting", "BankingApp")
        
        try:
            self._init_ui()
        except Exception as e:
            if ERROR_HANDLING_AVAILABLE:
                handle_error(e, "BankingApp initialization", show_user=True, parent=self)
            else:
                raise

    def _init_ui(self) -> None:
        self.setWindowTitle('Group 12 Bank - Ghana\'s Premier Banking Experience')
        self.setMinimumSize(1000, 700)
        self.resize(1200, 800)
        
        # Set professional color scheme
        palette = QPalette()
        palette.setColor(QPalette.ColorRole.Window, QColor(BankingColors.SURFACE))
        palette.setColor(QPalette.ColorRole.WindowText, QColor(BankingColors.TEXT_PRIMARY))
        palette.setColor(QPalette.ColorRole.Base, QColor(BankingColors.BACKGROUND))
        palette.setColor(QPalette.ColorRole.AlternateBase, QColor(BankingColors.SURFACE))
        palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(BankingColors.BACKGROUND))
        palette.setColor(QPalette.ColorRole.ToolTipText, QColor(BankingColors.TEXT_PRIMARY))
        palette.setColor(QPalette.ColorRole.Text, QColor(BankingColors.TEXT_PRIMARY))
        palette.setColor(QPalette.ColorRole.Button, QColor(BankingColors.SURFACE))
        palette.setColor(QPalette.ColorRole.ButtonText, QColor(BankingColors.TEXT_PRIMARY))
        palette.setColor(QPalette.ColorRole.BrightText, QColor(BankingColors.DANGER))
        palette.setColor(QPalette.ColorRole.Link, QColor(BankingColors.PRIMARY))
        palette.setColor(QPalette.ColorRole.Highlight, QColor(BankingColors.PRIMARY))
        palette.setColor(QPalette.ColorRole.HighlightedText, QColor(BankingColors.BACKGROUND))
        self.setPalette(palette)
        
        # Create stacked widget for login and main app
        self.stacked_widget = QStackedWidget()
        
        # Create login window
        self.login_window = LoginWindow()
        self.login_window.login_successful.connect(self._on_login_successful)
        
        # Create main banking interface
        self.main_widget = QWidget()
        self._setup_main_interface()
        
        # Add widgets to stack
        self.stacked_widget.addWidget(self.login_window)
        self.stacked_widget.addWidget(self.main_widget)
        
        # Set login as initial widget
        self.stacked_widget.setCurrentWidget(self.login_window)
        
        self.setCentralWidget(self.stacked_widget)
        
        # Apply professional styling
        self.setStyleSheet(get_main_window_style())

    def _setup_main_interface(self) -> None:
        """Setup the main banking interface with professional design"""
        layout = QVBoxLayout(self.main_widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Professional header with user info and logout button
        header_widget = self._create_professional_header()
        layout.addWidget(header_widget)
        
        # Create scroll area for main content
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
            QScrollBar:vertical {
                border: none;
                background: #f0f0f0;
                width: 12px;
                border-radius: 6px;
                margin: 0;
            }
            QScrollBar::handle:vertical {
                background: #c0c0c0;
                border-radius: 6px;
                min-height: 30px;
                margin: 2px;
            }
            QScrollBar::handle:vertical:hover {
                background: #a0a0a0;
            }
            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        
        # Create content widget for scroll area
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)
        
        # Create tab widget for main banking features with professional styling
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet(get_tab_widget_style())
        
        # Create tabs (will be updated with user info)
        self.dashboard_tab = DashboardTab()
        self.dashboard_tab.navigate_to_tab.connect(self._navigate_to_tab)
        
        self.tabs.addTab(self.dashboard_tab, '🏠 Dashboard')
        self.tabs.addTab(ATMTab(), '🏧 ATM')
        self.tabs.addTab(OnlineBankingTab(), '💻 Online Banking')
        self.tabs.addTab(LoansTab(), '💰 Loans')
        self.tabs.addTab(TransfersTab(), '💸 Transfers & Bill Pay')
        self.tabs.addTab(SecurityTab(), '🔒 Security')
        
        content_layout.addWidget(self.tabs)
        
        # Set content widget to scroll area
        scroll_area.setWidget(content_widget)
        layout.addWidget(scroll_area)
        
        # Professional footer with status info
        footer_widget = self._create_professional_footer()
        layout.addWidget(footer_widget)

    def _create_professional_header(self) -> QWidget:
        """Create professional header with branding and user info"""
        header_widget = QWidget()
        header_widget.setFixedHeight(80)
        header_widget.setStyleSheet(get_header_style())
        
        header_layout = QHBoxLayout(header_widget)
        header_layout.setContentsMargins(30, 15, 30, 15)
        
        # Bank logo and branding
        branding_layout = QVBoxLayout()
        bank_name = ProfessionalLabel("Group 12 Bank", variant="h2", color="accent")
        tagline = ProfessionalLabel("Ghana's Premier Banking Experience", variant="caption", color="secondary")
        
        branding_layout.addWidget(bank_name)
        branding_layout.addWidget(tagline)
        branding_layout.setSpacing(2)
        header_layout.addLayout(branding_layout)
        
        # Spacer
        header_layout.addStretch()
        
        # User info area
        user_layout = QVBoxLayout()
        
        # User info label (will be updated when user logs in)
        self.user_info_label = ProfessionalLabel("Welcome to Group 12 Bank", variant="h4", color="primary")
        user_layout.addWidget(self.user_info_label)
        
        # User actions layout
        actions_layout = QHBoxLayout()
        
        # Logout button
        self.logout_btn = ProfessionalButton("🚪 Logout", variant="danger")
        self.logout_btn.setFixedSize(120, 40)
        self.logout_btn.clicked.connect(self._logout)
        actions_layout.addWidget(self.logout_btn)
        
        user_layout.addLayout(actions_layout)
        user_layout.setSpacing(8)
        header_layout.addLayout(user_layout)
        
        return header_widget
    
    def _create_professional_footer(self) -> QWidget:
        """Create professional footer with status information"""
        footer_widget = QWidget()
        footer_widget.setFixedHeight(50)
        footer_widget.setStyleSheet(get_footer_style())
        
        footer_layout = QHBoxLayout(footer_widget)
        footer_layout.setContentsMargins(30, 10, 30, 10)
        
        # Status information
        status_label = ProfessionalLabel("🟢 System Status: Online", variant="small", color="success")
        footer_layout.addWidget(status_label)
        
        footer_layout.addStretch()
        
        # Version and support info
        support_label = ProfessionalLabel("24/7 Support: +233-XXX-XXXX | Version 1.0", variant="small", color="muted")
        footer_layout.addWidget(support_label)
        
        return footer_widget

    def _on_login_successful(self, user: User) -> None:
        try:
            if ERROR_HANDLING_AVAILABLE:
                log_info(f"User login successful: {user.username}", "BankingApp")
            
            self.current_user = user
            self.dashboard_tab = DashboardTab(user)
            self.dashboard_tab.navigate_to_tab.connect(self._navigate_to_tab)
            
        except Exception as e:
            if ERROR_HANDLING_AVAILABLE:
                handle_error(e, "Login success handling", show_user=True, parent=self)
            else:
                raise
        
        # Update the dashboard tab
        self.tabs.removeTab(0)  # Remove old dashboard
        self.tabs.insertTab(0, self.dashboard_tab, '🏠 Dashboard')
        self.tabs.setCurrentIndex(0)
        
        # Update user info in header
        self.user_info_label.setText(f"Welcome, {user.full_name}")
        
        # Switch to main interface
        self.stacked_widget.setCurrentWidget(self.main_widget)
        
        # Update window title with user info
        self.setWindowTitle(f'Group 12 Bank - Welcome, {user.full_name}')

    def _navigate_to_tab(self, tab_name: str) -> None:
        # Find and switch to the specified tab
        for i in range(self.tabs.count()):
            if self.tabs.tabText(i) == tab_name:
                self.tabs.setCurrentIndex(i)
                break

    def _logout(self) -> None:
        # Clear current user
        self.current_user = None
        
        # Reset user info label
        self.user_info_label.setText("Welcome to Group 12 Bank")
        
        # Reset window title
        self.setWindowTitle('Group 12 Bank - Ghana\'s Premier Banking Experience')
        
        # Switch back to login screen
        self.stacked_widget.setCurrentWidget(self.login_window)
        
        # Clear any user data if needed
        from banking_app.core.auth.user_manager import UserManager
        user_manager = UserManager()
        user_manager.logout()


def run_app() -> None:
    app = QApplication(sys.argv)
    app.setApplicationName("Group 12 Bank")
    app.setApplicationVersion("1.0")
    
    # Set application style
    app.setStyle('Fusion')
    
    window = BankingApp()
    window.show()
    sys.exit(app.exec())
