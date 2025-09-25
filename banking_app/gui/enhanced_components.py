"""
Group 12 Bank - Enhanced UI Components
Advanced UI components with comprehensive utilities
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, 
    QLineEdit, QTextEdit, QComboBox, QDateEdit, QSpinBox,
    QDoubleSpinBox, QProgressBar, QSlider, QCheckBox, QRadioButton,
    QGroupBox, QFrame, QScrollArea, QTableWidget, QTableWidgetItem,
    QHeaderView, QTabWidget, QSplitter, QToolButton, QMenu,
    QMessageBox, QFileDialog, QInputDialog, QDialog
)
from PyQt6.QtCore import Qt, QTimer, pyqtSignal, QPropertyAnimation, QEasingCurve, QRect
from PyQt6.QtGui import QFont, QPixmap, QIcon, QPalette, QColor
from typing import Dict, List, Any, Optional, Callable
import os
from datetime import datetime, date

from .design_system import BankingColors, BankingFonts, BankingSpacing
from ..core.utilities import BankingUtils, ValidationUtils, SecurityUtils


class EnhancedCard(QFrame):
    """Enhanced card component with utilities"""
    
    def __init__(self, title: str = "", subtitle: str = "", parent=None):
        super().__init__(parent)
        self.title = title
        self.subtitle = subtitle
        self._setup_ui()
        self._setup_styling()
    
    def _setup_ui(self):
        """Setup UI layout"""
        self.setFrameStyle(QFrame.Shape.Box)
        self.setLineWidth(0)
        
        layout = QVBoxLayout(self)
        layout.setSpacing(BankingSpacing.SMALL)
        layout.setContentsMargins(BankingSpacing.MEDIUM, BankingSpacing.MEDIUM, 
                                 BankingSpacing.MEDIUM, BankingSpacing.MEDIUM)
        
        # Title and subtitle
        if self.title:
            self.title_label = QLabel(self.title)
            self.title_label.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_HEADING, QFont.Weight.Bold))
            self.title_label.setStyleSheet(f"color: {BankingColors.TEXT_PRIMARY}; margin-bottom: 4px;")
            layout.addWidget(self.title_label)
        
        if self.subtitle:
            self.subtitle_label = QLabel(self.subtitle)
            self.subtitle_label.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_BODY))
            self.subtitle_label.setStyleSheet(f"color: {BankingColors.TEXT_SECONDARY}; margin-bottom: 8px;")
            layout.addWidget(self.subtitle_label)
        
        # Content area
        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.content_widget)
    
    def _setup_styling(self):
        """Setup card styling"""
        self.setStyleSheet(f"""
            EnhancedCard {{
                background-color: {BankingColors.SURFACE};
                border: 1px solid {BankingColors.BORDER};
                border-radius: 12px;
                margin: 4px;
            }}
            EnhancedCard:hover {{
                border: 1px solid {BankingColors.PRIMARY_LIGHT};
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
            }}
        """)
    
    def add_widget(self, widget: QWidget):
        """Add widget to content area"""
        self.content_layout.addWidget(widget)
    
    def add_layout(self, layout: QVBoxLayout):
        """Add layout to content area"""
        self.content_layout.addLayout(layout)
    
    def clear_content(self):
        """Clear all content widgets"""
        while self.content_layout.count():
            child = self.content_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()


class EnhancedButton(QPushButton):
    """Enhanced button with utilities"""
    
    def __init__(self, text: str = "", icon_path: str = "", button_type: str = "primary", parent=None):
        super().__init__(text, parent)
        self.button_type = button_type
        self.icon_path = icon_path
        self._setup_ui()
        self._setup_styling()
    
    def _setup_ui(self):
        """Setup button UI"""
        if self.icon_path and os.path.exists(self.icon_path):
            self.setIcon(QIcon(self.icon_path))
        
        self.setMinimumHeight(44)
        self.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_BODY, QFont.Weight.Medium))
    
    def _setup_styling(self):
        """Setup button styling based on type"""
        if self.button_type == "primary":
            self.setStyleSheet(f"""
                EnhancedButton {{
                    background-color: {BankingColors.PRIMARY};
                    color: white;
                    border: none;
                    border-radius: 8px;
                    padding: 12px 24px;
                    font-weight: 600;
                }}
                EnhancedButton:hover {{
                    background-color: {BankingColors.PRIMARY_DARK};
                }}
                EnhancedButton:pressed {{
                    background-color: {BankingColors.PRIMARY_DARK};
                }}
                EnhancedButton:disabled {{
                    background-color: {BankingColors.DISABLED};
                    color: {BankingColors.TEXT_DISABLED};
                }}
            """)
        elif self.button_type == "secondary":
            self.setStyleSheet(f"""
                EnhancedButton {{
                    background-color: transparent;
                    color: {BankingColors.PRIMARY};
                    border: 2px solid {BankingColors.PRIMARY};
                    border-radius: 8px;
                    padding: 10px 22px;
                    font-weight: 600;
                }}
                EnhancedButton:hover {{
                    background-color: {BankingColors.PRIMARY_LIGHT};
                    color: white;
                }}
                EnhancedButton:pressed {{
                    background-color: {BankingColors.PRIMARY};
                }}
            """)
        elif self.button_type == "danger":
            self.setStyleSheet(f"""
                EnhancedButton {{
                    background-color: {BankingColors.ERROR};
                    color: white;
                    border: none;
                    border-radius: 8px;
                    padding: 12px 24px;
                    font-weight: 600;
                }}
                EnhancedButton:hover {{
                    background-color: #c53030;
                }}
                EnhancedButton:pressed {{
                    background-color: #9b2c2c;
                }}
            """)
    
    def set_loading(self, loading: bool = True):
        """Set button loading state"""
        if loading:
            self.setEnabled(False)
            self.setText("Loading...")
        else:
            self.setEnabled(True)
            # Restore original text if needed


class EnhancedInput(QLineEdit):
    """Enhanced input field with validation utilities"""
    
    validation_changed = pyqtSignal(bool)
    
    def __init__(self, placeholder: str = "", input_type: str = "text", parent=None):
        super().__init__(parent)
        self.input_type = input_type
        self.placeholder_text = placeholder
        self.is_valid = False
        self._setup_ui()
        self._setup_styling()
        self._setup_validation()
    
    def _setup_ui(self):
        """Setup input UI"""
        self.setPlaceholderText(self.placeholder_text)
        self.setMinimumHeight(48)
        self.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_BODY))
    
    def _setup_styling(self):
        """Setup input styling"""
        self.setStyleSheet(f"""
            EnhancedInput {{
                background-color: {BankingColors.SURFACE};
                border: 2px solid {BankingColors.BORDER};
                border-radius: 8px;
                padding: 12px 16px;
                font-size: {BankingFonts.SIZE_BODY}px;
                color: {BankingColors.TEXT_PRIMARY};
            }}
            EnhancedInput:focus {{
                border: 2px solid {BankingColors.PRIMARY};
                background-color: white;
            }}
            EnhancedInput:hover {{
                border: 2px solid {BankingColors.PRIMARY_LIGHT};
            }}
            EnhancedInput:invalid {{
                border: 2px solid {BankingColors.ERROR};
            }}
        """)
    
    def _setup_validation(self):
        """Setup input validation"""
        self.textChanged.connect(self._validate_input)
    
    def _validate_input(self):
        """Validate input based on type"""
        text = self.text().strip()
        
        if self.input_type == "email":
            self.is_valid = BankingUtils.validate_email(text)
        elif self.input_type == "phone":
            self.is_valid = BankingUtils.validate_phone(text)
        elif self.input_type == "amount":
            try:
                BankingUtils.validate_amount(text)
                self.is_valid = True
            except ValueError:
                self.is_valid = False
        elif self.input_type == "name":
            self.is_valid = ValidationUtils.validate_name(text)
        elif self.input_type == "account_number":
            self.is_valid = BankingUtils.validate_account_number(text)
        else:
            self.is_valid = len(text) > 0
        
        self.validation_changed.emit(self.is_valid)
        self._update_styling()
    
    def _update_styling(self):
        """Update styling based on validation state"""
        if self.is_valid:
            self.setStyleSheet(f"""
                EnhancedInput {{
                    background-color: {BankingColors.SURFACE};
                    border: 2px solid {BankingColors.SUCCESS};
                    border-radius: 8px;
                    padding: 12px 16px;
                    font-size: {BankingFonts.SIZE_BODY}px;
                    color: {BankingColors.TEXT_PRIMARY};
                }}
                EnhancedInput:focus {{
                    border: 2px solid {BankingColors.PRIMARY};
                    background-color: white;
                }}
            """)
        else:
            self.setStyleSheet(f"""
                EnhancedInput {{
                    background-color: {BankingColors.SURFACE};
                    border: 2px solid {BankingColors.ERROR};
                    border-radius: 8px;
                    padding: 12px 16px;
                    font-size: {BankingFonts.SIZE_BODY}px;
                    color: {BankingColors.TEXT_PRIMARY};
                }}
                EnhancedInput:focus {{
                    border: 2px solid {BankingColors.PRIMARY};
                    background-color: white;
                }}
            """)
    
    def get_validated_value(self):
        """Get validated value based on input type"""
        text = self.text().strip()
        
        if self.input_type == "amount":
            try:
                return BankingUtils.validate_amount(text)
            except ValueError:
                return 0.0
        elif self.input_type == "phone":
            return BankingUtils.format_phone(text)
        else:
            return text


class EnhancedComboBox(QComboBox):
    """Enhanced combo box with utilities"""
    
    def __init__(self, items: List[str] = None, parent=None):
        super().__init__(parent)
        self.items = items or []
        self._setup_ui()
        self._setup_styling()
    
    def _setup_ui(self):
        """Setup combo box UI"""
        self.addItems(self.items)
        self.setMinimumHeight(48)
        self.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_BODY))
    
    def _setup_styling(self):
        """Setup combo box styling"""
        self.setStyleSheet(f"""
            EnhancedComboBox {{
                background-color: {BankingColors.SURFACE};
                border: 2px solid {BankingColors.BORDER};
                border-radius: 8px;
                padding: 8px 16px;
                font-size: {BankingFonts.SIZE_BODY}px;
                color: {BankingColors.TEXT_PRIMARY};
            }}
            EnhancedComboBox:focus {{
                border: 2px solid {BankingColors.PRIMARY};
            }}
            EnhancedComboBox:hover {{
                border: 2px solid {BankingColors.PRIMARY_LIGHT};
            }}
            EnhancedComboBox::drop-down {{
                border: none;
                width: 30px;
            }}
            EnhancedComboBox::down-arrow {{
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid {BankingColors.TEXT_SECONDARY};
                margin-right: 10px;
            }}
        """)


class EnhancedDateEdit(QDateEdit):
    """Enhanced date edit with utilities"""
    
    def __init__(self, default_date: date = None, parent=None):
        super().__init__(parent)
        self.default_date = default_date or date.today()
        self._setup_ui()
        self._setup_styling()
    
    def _setup_ui(self):
        """Setup date edit UI"""
        self.setDate(self.default_date)
        self.setMinimumHeight(48)
        self.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_BODY))
        self.setCalendarPopup(True)
    
    def _setup_styling(self):
        """Setup date edit styling"""
        self.setStyleSheet(f"""
            EnhancedDateEdit {{
                background-color: {BankingColors.SURFACE};
                border: 2px solid {BankingColors.BORDER};
                border-radius: 8px;
                padding: 8px 16px;
                font-size: {BankingFonts.SIZE_BODY}px;
                color: {BankingColors.TEXT_PRIMARY};
            }}
            EnhancedDateEdit:focus {{
                border: 2px solid {BankingColors.PRIMARY};
            }}
            EnhancedDateEdit:hover {{
                border: 2px solid {BankingColors.PRIMARY_LIGHT};
            }}
        """)


class EnhancedTable(QTableWidget):
    """Enhanced table with utilities"""
    
    def __init__(self, headers: List[str] = None, parent=None):
        super().__init__(parent)
        self.headers = headers or []
        self._setup_ui()
        self._setup_styling()
    
    def _setup_ui(self):
        """Setup table UI"""
        self.setColumnCount(len(self.headers))
        self.setHorizontalHeaderLabels(self.headers)
        
        # Configure table behavior
        self.setAlternatingRowColors(True)
        self.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.setSortingEnabled(True)
        
        # Configure header
        header = self.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        header.setStretchLastSection(True)
    
    def _setup_styling(self):
        """Setup table styling"""
        self.setStyleSheet(f"""
            EnhancedTable {{
                background-color: {BankingColors.SURFACE};
                border: 1px solid {BankingColors.BORDER};
                border-radius: 8px;
                gridline-color: {BankingColors.BORDER};
                selection-background-color: {BankingColors.PRIMARY_LIGHT};
            }}
            EnhancedTable::item {{
                padding: 12px;
                border-bottom: 1px solid {BankingColors.BORDER};
            }}
            EnhancedTable::item:selected {{
                background-color: {BankingColors.PRIMARY_LIGHT};
                color: white;
            }}
            QHeaderView::section {{
                background-color: {BankingColors.BACKGROUND};
                border: none;
                border-bottom: 2px solid {BankingColors.PRIMARY};
                padding: 12px;
                font-weight: 600;
                color: {BankingColors.TEXT_PRIMARY};
            }}
        """)
    
    def add_row(self, data: List[Any]):
        """Add row to table"""
        row = self.rowCount()
        self.insertRow(row)
        
        for col, value in enumerate(data):
            item = QTableWidgetItem(str(value))
            self.setItem(row, col, item)
    
    def clear_data(self):
        """Clear all data rows"""
        self.setRowCount(0)


class EnhancedProgressBar(QProgressBar):
    """Enhanced progress bar with utilities"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()
        self._setup_styling()
    
    def _setup_ui(self):
        """Setup progress bar UI"""
        self.setMinimum(0)
        self.setMaximum(100)
        self.setValue(0)
        self.setTextVisible(True)
    
    def _setup_styling(self):
        """Setup progress bar styling"""
        self.setStyleSheet(f"""
            EnhancedProgressBar {{
                border: 2px solid {BankingColors.BORDER};
                border-radius: 8px;
                text-align: center;
                font-weight: 600;
                color: {BankingColors.TEXT_PRIMARY};
            }}
            EnhancedProgressBar::chunk {{
                background-color: {BankingColors.PRIMARY};
                border-radius: 6px;
                margin: 2px;
            }}
        """)
    
    def set_progress(self, value: int, text: str = None):
        """Set progress with optional custom text"""
        self.setValue(value)
        if text:
            self.setFormat(f"{text} ({value}%)")
        else:
            self.setFormat(f"{value}%")


class UtilityDialog(QDialog):
    """Utility dialog for common operations"""
    
    def __init__(self, title: str = "Utility", parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setModal(True)
        self._setup_ui()
        self._setup_styling()
    
    def _setup_ui(self):
        """Setup dialog UI"""
        self.setMinimumSize(400, 300)
        
        layout = QVBoxLayout(self)
        layout.setSpacing(BankingSpacing.MEDIUM)
        layout.setContentsMargins(BankingSpacing.LARGE, BankingSpacing.LARGE, 
                                 BankingSpacing.LARGE, BankingSpacing.LARGE)
        
        # Content area
        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout(self.content_widget)
        layout.addWidget(self.content_widget)
        
        # Button area
        self.button_layout = QHBoxLayout()
        self.button_layout.addStretch()
        
        self.ok_button = EnhancedButton("OK", button_type="primary")
        self.cancel_button = EnhancedButton("Cancel", button_type="secondary")
        
        self.ok_button.clicked.connect(self.accept)
        self.cancel_button.clicked.connect(self.reject)
        
        self.button_layout.addWidget(self.cancel_button)
        self.button_layout.addWidget(self.ok_button)
        layout.addLayout(self.button_layout)
    
    def _setup_styling(self):
        """Setup dialog styling"""
        self.setStyleSheet(f"""
            UtilityDialog {{
                background-color: {BankingColors.SURFACE};
            }}
        """)


class CalculatorWidget(QWidget):
    """Built-in calculator widget"""
    
    calculation_completed = pyqtSignal(float)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_value = 0.0
        self.previous_value = 0.0
        self.operation = None
        self._setup_ui()
    
    def _setup_ui(self):
        """Setup calculator UI"""
        layout = QVBoxLayout(self)
        
        # Display
        self.display = QLineEdit("0")
        self.display.setReadOnly(True)
        self.display.setFont(QFont(BankingFonts.FAMILY_PRIMARY, 24, QFont.Weight.Bold))
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display.setStyleSheet(f"""
            QLineEdit {{
                background-color: {BankingColors.BACKGROUND};
                border: 2px solid {BankingColors.BORDER};
                border-radius: 8px;
                padding: 16px;
                font-size: 24px;
                color: {BankingColors.TEXT_PRIMARY};
            }}
        """)
        layout.addWidget(self.display)
        
        # Buttons
        buttons_layout = QVBoxLayout()
        
        # Row 1: Clear, Backspace, Divide
        row1 = QHBoxLayout()
        self.clear_btn = self._create_button("C", self._clear)
        self.backspace_btn = self._create_button("⌫", self._backspace)
        self.divide_btn = self._create_button("÷", lambda: self._set_operation("/"))
        row1.addWidget(self.clear_btn)
        row1.addWidget(self.backspace_btn)
        row1.addWidget(self.divide_btn)
        buttons_layout.addLayout(row1)
        
        # Row 2: 7, 8, 9, Multiply
        row2 = QHBoxLayout()
        for num in [7, 8, 9]:
            btn = self._create_button(str(num), lambda n=num: self._input_number(n))
            row2.addWidget(btn)
        self.multiply_btn = self._create_button("×", lambda: self._set_operation("*"))
        row2.addWidget(self.multiply_btn)
        buttons_layout.addLayout(row2)
        
        # Row 3: 4, 5, 6, Subtract
        row3 = QHBoxLayout()
        for num in [4, 5, 6]:
            btn = self._create_button(str(num), lambda n=num: self._input_number(n))
            row3.addWidget(btn)
        self.subtract_btn = self._create_button("-", lambda: self._set_operation("-"))
        row3.addWidget(self.subtract_btn)
        buttons_layout.addLayout(row3)
        
        # Row 4: 1, 2, 3, Add
        row4 = QHBoxLayout()
        for num in [1, 2, 3]:
            btn = self._create_button(str(num), lambda n=num: self._input_number(n))
            row4.addWidget(btn)
        self.add_btn = self._create_button("+", lambda: self._set_operation("+"))
        row4.addWidget(self.add_btn)
        buttons_layout.addLayout(row4)
        
        # Row 5: 0, ., =
        row5 = QHBoxLayout()
        self.zero_btn = self._create_button("0", lambda: self._input_number(0))
        self.decimal_btn = self._create_button(".", self._input_decimal)
        self.equals_btn = self._create_button("=", self._calculate)
        row5.addWidget(self.zero_btn)
        row5.addWidget(self.decimal_btn)
        row5.addWidget(self.equals_btn)
        buttons_layout.addLayout(row5)
        
        layout.addLayout(buttons_layout)
    
    def _create_button(self, text: str, callback: Callable) -> QPushButton:
        """Create calculator button"""
        btn = QPushButton(text)
        btn.setMinimumSize(60, 60)
        btn.setFont(QFont(BankingFonts.FAMILY_PRIMARY, 16, QFont.Weight.Bold))
        btn.clicked.connect(callback)
        btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {BankingColors.SURFACE};
                border: 2px solid {BankingColors.BORDER};
                border-radius: 8px;
                font-weight: 600;
            }}
            QPushButton:hover {{
                background-color: {BankingColors.PRIMARY_LIGHT};
                color: white;
            }}
            QPushButton:pressed {{
                background-color: {BankingColors.PRIMARY};
            }}
        """)
        return btn
    
    def _input_number(self, number: int):
        """Input number"""
        if self.display.text() == "0":
            self.display.setText(str(number))
        else:
            self.display.setText(self.display.text() + str(number))
    
    def _input_decimal(self):
        """Input decimal point"""
        if "." not in self.display.text():
            self.display.setText(self.display.text() + ".")
    
    def _clear(self):
        """Clear display"""
        self.display.setText("0")
        self.current_value = 0.0
        self.previous_value = 0.0
        self.operation = None
    
    def _backspace(self):
        """Backspace"""
        text = self.display.text()
        if len(text) > 1:
            self.display.setText(text[:-1])
        else:
            self.display.setText("0")
    
    def _set_operation(self, op: str):
        """Set operation"""
        self.previous_value = float(self.display.text())
        self.operation = op
        self.display.setText("0")
    
    def _calculate(self):
        """Calculate result"""
        if self.operation:
            current = float(self.display.text())
            
            if self.operation == "+":
                result = self.previous_value + current
            elif self.operation == "-":
                result = self.previous_value - current
            elif self.operation == "*":
                result = self.previous_value * current
            elif self.operation == "/":
                if current != 0:
                    result = self.previous_value / current
                else:
                    self.display.setText("Error")
                    return
            
            self.display.setText(str(result))
            self.current_value = result
            self.operation = None
            self.calculation_completed.emit(result)


class NotificationWidget(QWidget):
    """Notification widget for displaying messages"""
    
    def __init__(self, message: str = "", notification_type: str = "info", parent=None):
        super().__init__(parent)
        self.message = message
        self.notification_type = notification_type
        self._setup_ui()
        self._setup_styling()
    
    def _setup_ui(self):
        """Setup notification UI"""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(BankingSpacing.MEDIUM, BankingSpacing.SMALL, 
                                 BankingSpacing.MEDIUM, BankingSpacing.SMALL)
        
        # Icon
        self.icon_label = QLabel()
        icon_map = {
            "success": "✓",
            "error": "✗",
            "warning": "⚠",
            "info": "ℹ"
        }
        self.icon_label.setText(icon_map.get(self.notification_type, "ℹ"))
        self.icon_label.setFont(QFont(BankingFonts.FAMILY_PRIMARY, 16, QFont.Weight.Bold))
        layout.addWidget(self.icon_label)
        
        # Message
        self.message_label = QLabel(self.message)
        self.message_label.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_BODY))
        layout.addWidget(self.message_label)
        
        layout.addStretch()
        
        # Close button
        self.close_button = QPushButton("×")
        self.close_button.setFixedSize(24, 24)
        self.close_button.setFont(QFont(BankingFonts.FAMILY_PRIMARY, 14, QFont.Weight.Bold))
        self.close_button.clicked.connect(self.hide)
        layout.addWidget(self.close_button)
    
    def _setup_styling(self):
        """Setup notification styling"""
        color_map = {
            "success": BankingColors.SUCCESS,
            "error": BankingColors.ERROR,
            "warning": "#f6ad55",
            "info": BankingColors.INFO
        }
        
        bg_color = color_map.get(self.notification_type, BankingColors.INFO)
        
        self.setStyleSheet(f"""
            NotificationWidget {{
                background-color: {bg_color}20;
                border: 1px solid {bg_color};
                border-radius: 8px;
                margin: 4px;
            }}
            QLabel {{
                color: {BankingColors.TEXT_PRIMARY};
            }}
            QPushButton {{
                background-color: transparent;
                border: none;
                color: {BankingColors.TEXT_SECONDARY};
                font-weight: bold;
            }}
            QPushButton:hover {{
                color: {BankingColors.TEXT_PRIMARY};
            }}
        """)
