"""
Group 12 Bank - Clean Login Interface
No graphics effects, deployment-ready version
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                            QLineEdit, QPushButton, QTabWidget, QMessageBox,
                            QFormLayout, QGroupBox, QCheckBox, QComboBox,
                            QFrame, QSpacerItem, QSizePolicy,
                            QScrollArea, QGridLayout, QStackedWidget, QApplication)
from PyQt6.QtCore import Qt, pyqtSignal, QTimer
from PyQt6.QtGui import QFont, QPixmap, QPalette, QColor, QIcon
from banking_app.core.auth.user_manager import UserManager
from banking_app.core.exceptions.banking_exceptions import (
    AuthenticationError, SecurityError, UserNotFoundError
)


class CleanLoginWindow(QWidget):
    """Clean login window without graphics effects"""
    
    login_successful = pyqtSignal(dict)
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Group 12 Bank - Clean Login")
        self.setMinimumSize(400, 300)
        self.user_manager = UserManager()
        self._setup_ui()
    
    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)
        
        # Title
        title = QLabel("Group 12 Bank")
        title.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: #1e3a5f; margin-bottom: 20px;")
        layout.addWidget(title)
        
        # Login form
        form_frame = QFrame()
        form_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 2px solid #dee2e6;
                border-radius: 12px;
                padding: 20px;
            }
        """)
        
        form_layout = QVBoxLayout(form_frame)
        form_layout.setSpacing(15)
        
        # Username
        username_label = QLabel("Username:")
        username_label.setStyleSheet("font-weight: bold; color: #1e3a5f;")
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter your username")
        self.username_input.setMinimumHeight(40)
        self.username_input.setStyleSheet("""
            QLineEdit {
                border: 2px solid #dee2e6;
                border-radius: 8px;
                padding: 10px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border-color: #1e3a5f;
            }
        """)
        
        # Password
        password_label = QLabel("Password:")
        password_label.setStyleSheet("font-weight: bold; color: #1e3a5f;")
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setMinimumHeight(40)
        self.password_input.setStyleSheet("""
            QLineEdit {
                border: 2px solid #dee2e6;
                border-radius: 8px;
                padding: 10px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border-color: #1e3a5f;
            }
        """)
        
        # Login button
        self.login_button = QPushButton("Login")
        self.login_button.setMinimumHeight(45)
        self.login_button.setStyleSheet("""
            QPushButton {
                background-color: #1e3a5f;
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #2c5aa0;
            }
            QPushButton:pressed {
                background-color: #0f1d3e;
            }
        """)
        self.login_button.clicked.connect(self._handle_login)
        
        # Add to form
        form_layout.addWidget(username_label)
        form_layout.addWidget(self.username_input)
        form_layout.addWidget(password_label)
        form_layout.addWidget(self.password_input)
        form_layout.addWidget(self.login_button)
        
        layout.addWidget(form_frame)
        
        # Status label
        self.status_label = QLabel("")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setStyleSheet("color: #dc3545; font-weight: bold;")
        layout.addWidget(self.status_label)
    
    def _handle_login(self):
        """Handle login attempt"""
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        
        if not username or not password:
            self.status_label.setText("Please enter both username and password")
            return
        
        try:
            user = self.user_manager.authenticate_user(username, password)
            if user:
                user_data = {
                    'user_id': user.user_id,
                    'username': user.username,
                    'full_name': user.full_name,
                    'email': user.email
                }
                self.login_successful.emit(user_data)
                self.status_label.setText("Login successful!")
            else:
                self.status_label.setText("Invalid credentials")
        except Exception as e:
            self.status_label.setText(f"Login error: {str(e)}")


def run_clean_login():
    """Run the clean login application"""
    app = QApplication.instance()
    if app is None:
        app = QApplication([])
    
    window = CleanLoginWindow()
    window.show()
    
    return app.exec()


if __name__ == "__main__":
    run_clean_login()
