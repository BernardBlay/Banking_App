"""
Group 12 Bank - Ultra Modern Login Interface
Advanced UI with modern components, animations, and SensiFreightOps-style design
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTabWidget,
    QMessageBox, QFormLayout, QGroupBox, QCheckBox, QComboBox, QFrame,
    QSpacerItem, QSizePolicy, QScrollArea, QGridLayout, QStackedWidget,
    QApplication
)
from PyQt6.QtCore import Qt, pyqtSignal, QRect, QTimer
from PyQt6.QtGui import QFont, QPixmap, QPalette, QColor, QPainter, QLinearGradient, QIcon, QMovie

from banking_app.core.auth.user_manager import UserManager
from banking_app.core.exceptions.banking_exceptions import (
    AuthenticationError, SecurityError, UserNotFoundError
)
from .design_system import BankingColors, BankingFonts, BankingSpacing
from .simple_components import (
    SimpleCard as AnimatedCard, SimpleButton as ModernButton, 
    SimpleInput as ModernInput, SimpleStatusIndicator as StatusIndicator, 
    SimpleProgressBar as ModernProgressBar
)


class WelcomeScreen(QWidget):
    """Modern welcome screen with brand presentation"""
    
    login_requested = pyqtSignal()
    signup_requested = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self._setup_ui()
        self._setup_animations()
    
    def _setup_ui(self):
        """Setup the welcome screen UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(30)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Brand section
        brand_layout = QVBoxLayout()
        brand_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        brand_layout.setSpacing(15)
        
        # Logo/Brand icon placeholder
        self.brand_icon = QLabel("🏦")
        self.brand_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.brand_icon.setStyleSheet(f"""
            QLabel {{
                font-size: 80px;
                color: {BankingColors.PRIMARY};
                background: transparent;
            }}
        """)
        brand_layout.addWidget(self.brand_icon)
        
        # Bank name
        self.bank_name = QLabel("Group 12 Bank")
        self.bank_name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.bank_name.setFont(QFont(BankingFonts.FAMILY_PRIMARY, 42, QFont.Weight.Bold))
        self.bank_name.setStyleSheet(f"""
            QLabel {{
                color: {BankingColors.TEXT_PRIMARY};
                background: transparent;
                margin: 10px 0px;
            }}
        """)
        brand_layout.addWidget(self.bank_name)
        
        # Tagline
        self.tagline = QLabel("Your Future, Our Commitment")
        self.tagline.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.tagline.setFont(QFont(BankingFonts.FAMILY_PRIMARY, 18, QFont.Weight.Normal))
        self.tagline.setStyleSheet(f"""
            QLabel {{
                color: {BankingColors.TEXT_SECONDARY};
                background: transparent;
                font-style: italic;
            }}
        """)
        brand_layout.addWidget(self.tagline)
        
        layout.addLayout(brand_layout)
        layout.addSpacing(40)
        
        # Action buttons
        buttons_layout = QVBoxLayout()
        buttons_layout.setSpacing(20)
        buttons_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Login button
        self.login_button = ModernButton("Sign In to Your Account", variant="primary", size="large")
        self.login_button.clicked.connect(self.login_requested.emit)
        self.login_button.setMinimumWidth(350)
        buttons_layout.addWidget(self.login_button)
        
        # Signup button
        self.signup_button = ModernButton("Create New Account", variant="outline", size="large")
        self.signup_button.clicked.connect(self.signup_requested.emit)
        self.signup_button.setMinimumWidth(350)
        buttons_layout.addWidget(self.signup_button)
        
        layout.addLayout(buttons_layout)
        layout.addSpacing(40)
        
        # Features preview
        features_card = AnimatedCard(
            title="Why Choose Group 12 Bank?",
            subtitle="✓ Secure Banking  ✓ 24/7 Support  ✓ Modern Technology  ✓ Trusted Service"
        )
        features_card.setMaximumWidth(500)
        layout.addWidget(features_card, 0, Qt.AlignmentFlag.AlignCenter)
        
        # Set background gradient
        self.setStyleSheet(f"""
            WelcomeScreen {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {BankingColors.BACKGROUND_LIGHT},
                    stop:0.5 #ffffff,
                    stop:1 {BankingColors.PRIMARY_LIGHT});
            }}
        """)
    
    def _setup_animations(self):
        """Setup entrance animations - simplified"""
        # Simple fade in without complex effects
        pass


class ModernLoginForm(QWidget):
    """Ultra-modern login form with advanced animations"""
    
    login_successful = pyqtSignal(dict)
    back_requested = pyqtSignal()
    forgot_password = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.user_manager = UserManager()
        self._setup_ui()
        self._setup_form_validation()
        self._setup_animations()
    
    def _setup_ui(self):
        """Setup login form UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(20)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Back button
        back_layout = QHBoxLayout()
        self.back_button = ModernButton("← Back", variant="outline", size="small")
        self.back_button.clicked.connect(self.back_requested.emit)
        self.back_button.setMaximumWidth(100)
        back_layout.addWidget(self.back_button)
        back_layout.addStretch()
        layout.addLayout(back_layout)
        
        # Header
        header_layout = QVBoxLayout()
        header_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.setSpacing(10)
        
        self.title = QLabel("Welcome Back")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title.setFont(QFont(BankingFonts.FAMILY_PRIMARY, 32, QFont.Weight.Bold))
        self.title.setStyleSheet(f"color: {BankingColors.TEXT_PRIMARY}; background: transparent;")
        header_layout.addWidget(self.title)
        
        self.subtitle = QLabel("Sign in to your account to continue")
        self.subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.subtitle.setFont(QFont(BankingFonts.FAMILY_PRIMARY, 16))
        self.subtitle.setStyleSheet(f"color: {BankingColors.TEXT_SECONDARY}; background: transparent;")
        header_layout.addWidget(self.subtitle)
        
        layout.addLayout(header_layout)
        layout.addSpacing(20)
        
        # Main form card
        self.form_card = AnimatedCard()
        # Use existing layout instead of creating a new one
        form_layout = self.form_card.layout()
        form_layout.setContentsMargins(30, 25, 30, 25)
        form_layout.setSpacing(20)
        
        # Set maximum width for better responsiveness
        self.form_card.setMaximumWidth(500)
        
        # Status indicator
        self.status_indicator = StatusIndicator("idle", "Ready to sign in")
        form_layout.addWidget(self.status_indicator)
        
        # Form fields
        # Username field
        self.username_input = ModernInput(
            placeholder="Enter your username",
            floating_label="Username"
        )
        form_layout.addWidget(self.username_input)
        
        # Password field
        self.password_input = ModernInput(
            placeholder="Enter your password",
            floating_label="Password"
        )
        self.password_input.setEchoMode(self.password_input.EchoMode.Password)
        form_layout.addWidget(self.password_input)
        
        # Remember me and forgot password
        options_layout = QHBoxLayout()
        
        self.remember_checkbox = QCheckBox("Remember me")
        self.remember_checkbox.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_SMALL))
        self.remember_checkbox.setStyleSheet(f"""
            QCheckBox {{
                color: {BankingColors.TEXT_SECONDARY};
                background: transparent;
            }}
            QCheckBox::indicator {{
                width: 18px;
                height: 18px;
                border: 2px solid {BankingColors.BORDER};
                border-radius: 4px;
                background: white;
            }}
            QCheckBox::indicator:checked {{
                background: {BankingColors.PRIMARY};
                border-color: {BankingColors.PRIMARY};
            }}
        """)
        options_layout.addWidget(self.remember_checkbox)
        
        options_layout.addStretch()
        
        self.forgot_button = QPushButton("Forgot Password?")
        self.forgot_button.clicked.connect(self.forgot_password.emit)
        self.forgot_button.setStyleSheet(f"""
            QPushButton {{
                color: {BankingColors.PRIMARY};
                background: transparent;
                border: none;
                text-decoration: underline;
                font-size: {BankingFonts.SIZE_SMALL}px;
            }}
            QPushButton:hover {{
                color: {BankingColors.PRIMARY_DARK};
            }}
        """)
        options_layout.addWidget(self.forgot_button)
        
        form_layout.addLayout(options_layout)
        
        # Login button
        self.login_button = ModernButton("Sign In", variant="primary", size="large")
        self.login_button.clicked.connect(self._handle_login)
        form_layout.addWidget(self.login_button)
        
        # Progress bar for loading
        self.progress_bar = ModernProgressBar(animated=True)
        self.progress_bar.hide()
        form_layout.addWidget(self.progress_bar)
        
        layout.addWidget(self.form_card)
        
        # Set background
        self.setStyleSheet(f"""
            ModernLoginForm {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {BankingColors.BACKGROUND_LIGHT},
                    stop:1 #ffffff);
            }}
        """)
    
    def _setup_form_validation(self):
        """Setup real-time form validation"""
        self.username_input.textChanged.connect(self._validate_form)
        self.password_input.textChanged.connect(self._validate_form)
    
    def _setup_animations(self):
        """Setup form animations - simplified"""
        # Simple animations without complex effects
        pass
    
    def _validate_form(self):
        """Real-time form validation"""
        username = self.username_input.text().strip()
        password = self.password_input.text()
        
        if not username:
            self.status_indicator.set_status("idle", "Enter your username")
            self.login_button.setEnabled(False)
        elif not password:
            self.status_indicator.set_status("idle", "Enter your password")
            self.login_button.setEnabled(False)
        elif len(password) < 4:
            self.status_indicator.set_status("warning", "Password too short")
            self.login_button.setEnabled(False)
        else:
            self.status_indicator.set_status("success", "Ready to sign in")
            self.login_button.setEnabled(True)
    
    def _handle_login(self):
        """Handle login with modern UI feedback"""
        username = self.username_input.text().strip()
        password = self.password_input.text()
        
        if not username or not password:
            self._show_error("Please fill in all fields")
            return
        
        # Start loading state
        self.login_button.start_loading("Signing In")
        self.status_indicator.set_status("loading", "Authenticating...")
        self.progress_bar.show()
        self.progress_bar.set_value(30)
        
        # Disable form
        self._set_form_enabled(False)
        
        # Simulate authentication delay (replace with actual auth)
        QTimer.singleShot(1500, lambda: self._complete_login(username, password))
    
    def _complete_login(self, username, password):
        """Complete the login process"""
        try:
            self.progress_bar.set_value(70)
            
            # Attempt authentication
            user_data = self.user_manager.authenticate_user(username, password)
            
            self.progress_bar.set_value(100)
            self.status_indicator.set_status("success", "Login successful!")
            
            # Success animation
            QTimer.singleShot(800, lambda: self.login_successful.emit(user_data))
            
        except (AuthenticationError, UserNotFoundError) as e:
            self._show_error(str(e))
        except Exception as e:
            self._show_error(f"Login failed: {str(e)}")
    
    def _show_error(self, message):
        """Show error with modern styling"""
        self.login_button.stop_loading()
        self.progress_bar.hide()
        self.status_indicator.set_status("error", message)
        self._set_form_enabled(True)
        
        # Error animation
        self._shake_form()
    
    def _set_form_enabled(self, enabled):
        """Enable/disable form controls"""
        self.username_input.setEnabled(enabled)
        self.password_input.setEnabled(enabled)
        self.remember_checkbox.setEnabled(enabled)
        if enabled:
            self.login_button.stop_loading()
    
    def _shake_form(self):
        """Shake animation for errors - simplified"""
        # Simple visual feedback without complex animations
        pass


class ModernSignupForm(QWidget):
    """Ultra-modern signup form with step-by-step process"""
    
    signup_successful = pyqtSignal(dict)
    back_requested = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.user_manager = UserManager()
        self.current_step = 1
        self.total_steps = 3
        self._setup_ui()
        self._setup_animations()
    
    def _setup_ui(self):
        """Setup signup form UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(50, 30, 50, 30)
        layout.setSpacing(25)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Back button
        back_layout = QHBoxLayout()
        self.back_button = ModernButton("← Back", variant="outline", size="small")
        self.back_button.clicked.connect(self.back_requested.emit)
        self.back_button.setMaximumWidth(100)
        back_layout.addWidget(self.back_button)
        back_layout.addStretch()
        layout.addLayout(back_layout)
        
        # Header with progress
        header_layout = QVBoxLayout()
        header_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.setSpacing(15)
        
        self.title = QLabel("Create Your Account")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title.setFont(QFont(BankingFonts.FAMILY_PRIMARY, 32, QFont.Weight.Bold))
        self.title.setStyleSheet(f"color: {BankingColors.TEXT_PRIMARY}; background: transparent;")
        header_layout.addWidget(self.title)
        
        # Progress indicator
        self.progress_bar = ModernProgressBar(
            value=(self.current_step - 1) * 100 // (self.total_steps - 1),
            animated=True
        )
        self.progress_bar.setMaximumWidth(400)
        header_layout.addWidget(self.progress_bar, 0, Qt.AlignmentFlag.AlignCenter)
        
        self.step_label = QLabel(f"Step {self.current_step} of {self.total_steps}")
        self.step_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.step_label.setFont(QFont(BankingFonts.FAMILY_PRIMARY, 14))
        self.step_label.setStyleSheet(f"color: {BankingColors.TEXT_SECONDARY}; background: transparent;")
        header_layout.addWidget(self.step_label)
        
        layout.addLayout(header_layout)
        
        # Form container
        self.form_container = QStackedWidget()
        self._setup_step1()  # Personal info
        self._setup_step2()  # Account details
        self._setup_step3()  # Security setup
        
        layout.addWidget(self.form_container)
        
        # Set background
        self.setStyleSheet(f"""
            ModernSignupForm {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {BankingColors.BACKGROUND_LIGHT},
                    stop:1 #ffffff);
            }}
        """)
    
    def _setup_step1(self):
        """Setup step 1: Personal Information"""
        step1 = QWidget()
        layout = QVBoxLayout(step1)
        layout.setSpacing(20)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Form card
        form_card = AnimatedCard(
            title="Personal Information",
            subtitle="Tell us about yourself"
        )
        # Use existing layout instead of creating a new one
        form_layout = form_card.layout()
        form_layout.setContentsMargins(30, 25, 30, 25)
        form_layout.setSpacing(15)
        
        # Set maximum width for better responsiveness
        form_card.setMaximumWidth(500)
        
        # Status indicator
        self.step1_status = StatusIndicator("idle", "Fill in your personal details")
        form_layout.addWidget(self.step1_status)
        
        # Form fields
        self.first_name_input = ModernInput(placeholder="First Name", floating_label="First Name")
        self.last_name_input = ModernInput(placeholder="Last Name", floating_label="Last Name")
        self.email_input = ModernInput(placeholder="Email Address", floating_label="Email")
        self.phone_input = ModernInput(placeholder="Phone Number", floating_label="Phone")
        
        form_layout.addWidget(self.first_name_input)
        form_layout.addWidget(self.last_name_input)
        form_layout.addWidget(self.email_input)
        form_layout.addWidget(self.phone_input)
        
        # Continue button
        self.step1_continue = ModernButton("Continue", variant="primary", size="large")
        self.step1_continue.clicked.connect(self._next_step)
        form_layout.addWidget(self.step1_continue)
        
        layout.addWidget(form_card)
        self.form_container.addWidget(step1)
    
    def _setup_step2(self):
        """Setup step 2: Account Details"""
        step2 = QWidget()
        layout = QVBoxLayout(step2)
        layout.setSpacing(20)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        form_card = AnimatedCard(
            title="Account Details",
            subtitle="Choose your account preferences"
        )
        # Use existing layout instead of creating a new one
        form_layout = form_card.layout()
        form_layout.setContentsMargins(30, 25, 30, 25)
        form_layout.setSpacing(15)
        
        # Set maximum width for better responsiveness
        form_card.setMaximumWidth(500)
        
        # Status indicator
        self.step2_status = StatusIndicator("idle", "Set up your account")
        form_layout.addWidget(self.step2_status)
        
        # Form fields
        self.username_input = ModernInput(placeholder="Choose Username", floating_label="Username")
        self.password_input = ModernInput(placeholder="Create Password", floating_label="Password")
        self.password_input.setEchoMode(self.password_input.EchoMode.Password)
        self.confirm_password_input = ModernInput(placeholder="Confirm Password", floating_label="Confirm Password")
        self.confirm_password_input.setEchoMode(self.confirm_password_input.EchoMode.Password)
        
        # Account type selection
        account_type_layout = QVBoxLayout()
        account_type_label = QLabel("Account Type")
        account_type_label.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_BODY, QFont.Weight.Medium))
        account_type_label.setStyleSheet(f"color: {BankingColors.TEXT_PRIMARY}; margin-bottom: 10px;")
        
        self.account_type_combo = QComboBox()
        self.account_type_combo.addItems(["Checking Account", "Savings Account", "Premium Account"])
        self.account_type_combo.setMinimumHeight(48)
        self.account_type_combo.setStyleSheet(f"""
            QComboBox {{
                background-color: {BankingColors.SURFACE};
                border: 2px solid {BankingColors.BORDER};
                border-radius: 12px;
                padding: 12px 16px;
                font-size: {BankingFonts.SIZE_BODY}px;
                color: {BankingColors.TEXT_PRIMARY};
            }}
            QComboBox:focus {{
                border-color: {BankingColors.PRIMARY};
            }}
            QComboBox::drop-down {{
                border: none;
                width: 30px;
            }}
            QComboBox::down-arrow {{
                image: none;
                border: none;
            }}
        """)
        
        account_type_layout.addWidget(account_type_label)
        account_type_layout.addWidget(self.account_type_combo)
        
        form_layout.addWidget(self.username_input)
        form_layout.addWidget(self.password_input)
        form_layout.addWidget(self.confirm_password_input)
        form_layout.addLayout(account_type_layout)
        
        # Navigation buttons
        nav_layout = QHBoxLayout()
        self.step2_back = ModernButton("Back", variant="outline")
        self.step2_back.clicked.connect(self._prev_step)
        self.step2_continue = ModernButton("Continue", variant="primary")
        self.step2_continue.clicked.connect(self._next_step)
        
        nav_layout.addWidget(self.step2_back)
        nav_layout.addStretch()
        nav_layout.addWidget(self.step2_continue)
        
        form_layout.addLayout(nav_layout)
        
        layout.addWidget(form_card)
        self.form_container.addWidget(step2)
    
    def _setup_step3(self):
        """Setup step 3: Security Setup"""
        step3 = QWidget()
        layout = QVBoxLayout(step3)
        layout.setSpacing(20)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        form_card = AnimatedCard(
            title="Security Setup",
            subtitle="Secure your account with additional protection"
        )
        # Use existing layout instead of creating a new one
        form_layout = form_card.layout()
        form_layout.setContentsMargins(30, 25, 30, 25)
        form_layout.setSpacing(15)
        
        # Set maximum width for better responsiveness
        form_card.setMaximumWidth(500)
        
        # Status indicator
        self.step3_status = StatusIndicator("idle", "Complete your security setup")
        form_layout.addWidget(self.step3_status)
        
        # Security questions
        security_layout = QVBoxLayout()
        
        security_label = QLabel("Security Question")
        security_label.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_BODY, QFont.Weight.Medium))
        security_label.setStyleSheet(f"color: {BankingColors.TEXT_PRIMARY}; margin-bottom: 10px;")
        
        self.security_question_combo = QComboBox()
        security_questions = [
            "What was your childhood nickname?",
            "What is your favorite movie?",
            "What was the name of your first pet?",
            "In what city were you born?",
            "What is your mother's maiden name?"
        ]
        self.security_question_combo.addItems(security_questions)
        self.security_question_combo.setMinimumHeight(48)
        self.security_question_combo.setStyleSheet(f"""
            QComboBox {{
                background-color: {BankingColors.SURFACE};
                border: 2px solid {BankingColors.BORDER};
                border-radius: 12px;
                padding: 12px 16px;
                font-size: {BankingFonts.SIZE_BODY}px;
                color: {BankingColors.TEXT_PRIMARY};
            }}
        """)
        
        self.security_answer_input = ModernInput(
            placeholder="Your Answer", 
            floating_label="Security Answer"
        )
        
        security_layout.addWidget(security_label)
        security_layout.addWidget(self.security_question_combo)
        security_layout.addWidget(self.security_answer_input)
        
        form_layout.addLayout(security_layout)
        
        # Terms and conditions
        terms_layout = QVBoxLayout()
        self.terms_checkbox = QCheckBox("I agree to the Terms and Conditions")
        self.terms_checkbox.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_SMALL))
        self.terms_checkbox.setStyleSheet(f"""
            QCheckBox {{
                color: {BankingColors.TEXT_SECONDARY};
                background: transparent;
            }}
            QCheckBox::indicator {{
                width: 18px;
                height: 18px;
                border: 2px solid {BankingColors.BORDER};
                border-radius: 4px;
                background: white;
            }}
            QCheckBox::indicator:checked {{
                background: {BankingColors.PRIMARY};
                border-color: {BankingColors.PRIMARY};
            }}
        """)
        
        self.privacy_checkbox = QCheckBox("I agree to the Privacy Policy")
        self.privacy_checkbox.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_SMALL))
        self.privacy_checkbox.setStyleSheet(self.terms_checkbox.styleSheet())
        
        terms_layout.addWidget(self.terms_checkbox)
        terms_layout.addWidget(self.privacy_checkbox)
        form_layout.addLayout(terms_layout)
        
        # Navigation buttons
        nav_layout = QHBoxLayout()
        self.step3_back = ModernButton("Back", variant="outline")
        self.step3_back.clicked.connect(self._prev_step)
        self.create_account_button = ModernButton("Create Account", variant="success", size="large")
        self.create_account_button.clicked.connect(self._handle_signup)
        
        nav_layout.addWidget(self.step3_back)
        nav_layout.addStretch()
        nav_layout.addWidget(self.create_account_button)
        
        form_layout.addLayout(nav_layout)
        
        layout.addWidget(form_card)
        self.form_container.addWidget(step3)
    
    def _setup_animations(self):
        """Setup form animations - simplified"""
        # Simple animations without complex effects
        pass
    
    def _next_step(self):
        """Move to next step"""
        if self.current_step < self.total_steps:
            self.current_step += 1
            self.form_container.setCurrentIndex(self.current_step - 1)
            self._update_progress()
    
    def _prev_step(self):
        """Move to previous step"""
        if self.current_step > 1:
            self.current_step -= 1
            self.form_container.setCurrentIndex(self.current_step - 1)
            self._update_progress()
    
    def _update_progress(self):
        """Update progress bar and label"""
        progress_value = ((self.current_step - 1) / (self.total_steps - 1)) * 100
        self.progress_bar.set_value(progress_value)
        self.step_label.setText(f"Step {self.current_step} of {self.total_steps}")
    
    def _handle_signup(self):
        """Handle account creation"""
        # Validate all fields
        if not self._validate_all_steps():
            return
        
        # Start loading
        self.create_account_button.start_loading("Creating Account")
        self.step3_status.set_status("loading", "Creating your account...")
        
        # Simulate account creation delay
        QTimer.singleShot(2000, self._complete_signup)
    
    def _validate_all_steps(self):
        """Validate all form steps"""
        # Step 1 validation
        if not all([
            self.first_name_input.text().strip(),
            self.last_name_input.text().strip(),
            self.email_input.text().strip(),
            self.phone_input.text().strip()
        ]):
            self._show_error("Please fill in all personal information fields")
            return False
        
        # Step 2 validation
        password = self.password_input.text()
        confirm_password = self.confirm_password_input.text()
        
        if not all([
            self.username_input.text().strip(),
            password,
            confirm_password
        ]):
            self._show_error("Please fill in all account details")
            return False
        
        if password != confirm_password:
            self._show_error("Passwords do not match")
            return False
        
        # Step 3 validation
        if not self.security_answer_input.text().strip():
            self._show_error("Please provide a security answer")
            return False
        
        if not (self.terms_checkbox.isChecked() and self.privacy_checkbox.isChecked()):
            self._show_error("Please accept the terms and privacy policy")
            return False
        
        return True
    
    def _complete_signup(self):
        """Complete the signup process"""
        try:
            # Collect user data
            user_data = {
                'first_name': self.first_name_input.text().strip(),
                'last_name': self.last_name_input.text().strip(),
                'email': self.email_input.text().strip(),
                'phone': self.phone_input.text().strip(),
                'username': self.username_input.text().strip(),
                'password': self.password_input.text(),
                'account_type': self.account_type_combo.currentText(),
                'security_question': self.security_question_combo.currentText(),
                'security_answer': self.security_answer_input.text().strip()
            }
            
            # Create user account
            created_user = self.user_manager.create_user(
                username=user_data['username'],
                password=user_data['password'],
                first_name=user_data['first_name'],
                last_name=user_data['last_name'],
                email=user_data['email'],
                phone=user_data['phone']
            )
            
            self.step3_status.set_status("success", "Account created successfully!")
            
            # Success animation and completion
            QTimer.singleShot(1000, lambda: self.signup_successful.emit(created_user))
            
        except Exception as e:
            self._show_error(f"Failed to create account: {str(e)}")
    
    def _show_error(self, message):
        """Show error message"""
        self.create_account_button.stop_loading()
        
        # Show error on current step's status indicator
        if self.current_step == 1:
            self.step1_status.set_status("error", message)
        elif self.current_step == 2:
            self.step2_status.set_status("error", message)
        else:
            self.step3_status.set_status("error", message)


class ModernLoginWindow(QWidget):
    """Main modern login window container"""
    
    login_successful = pyqtSignal(dict)
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Group 12 Bank - Modern Banking")
        self.setMinimumSize(900, 700)
        self.resize(1000, 750)
        self._setup_ui()
        self._center_window()
    
    def _setup_ui(self):
        """Setup main window UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Create scroll area for the entire login interface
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
        
        # Stack to handle different screens
        self.screen_stack = QStackedWidget()
        
        # Welcome screen
        self.welcome_screen = WelcomeScreen()
        self.welcome_screen.login_requested.connect(self._show_login)
        self.welcome_screen.signup_requested.connect(self._show_signup)
        self.screen_stack.addWidget(self.welcome_screen)
        
        # Login form
        self.login_form = ModernLoginForm()
        self.login_form.login_successful.connect(self.login_successful.emit)
        self.login_form.back_requested.connect(self._show_welcome)
        self.screen_stack.addWidget(self.login_form)
        
        # Signup form
        self.signup_form = ModernSignupForm()
        self.signup_form.signup_successful.connect(self.login_successful.emit)
        self.signup_form.back_requested.connect(self._show_welcome)
        self.screen_stack.addWidget(self.signup_form)
        
        # Set the stack as the scroll area widget
        scroll_area.setWidget(self.screen_stack)
        layout.addWidget(scroll_area)
    
    def _show_welcome(self):
        """Show welcome screen"""
        self.screen_stack.setCurrentWidget(self.welcome_screen)
    
    def _show_login(self):
        """Show login form"""
        self.screen_stack.setCurrentWidget(self.login_form)
    
    def _show_signup(self):
        """Show signup form"""
        self.screen_stack.setCurrentWidget(self.signup_form)
    
    def _center_window(self):
        """Center window on screen"""
        screen = QApplication.primaryScreen()
        screen_geometry = screen.availableGeometry()
        window_geometry = self.geometry()
        
        x = (screen_geometry.width() - window_geometry.width()) // 2
        y = (screen_geometry.height() - window_geometry.height()) // 2
        
        self.move(x, y)


# For backwards compatibility
class LoginWindow(ModernLoginWindow):
    """Alias for backwards compatibility"""
    pass