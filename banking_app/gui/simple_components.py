"""
Group 12 Bank - Ultra Simple UI Components
Minimal components with no graphics effects to completely eliminate painter conflicts
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFrame,
    QLineEdit, QScrollArea, QGroupBox, QComboBox, QSizePolicy, QApplication, QProgressBar
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QColor
from .design_system import BankingColors, BankingFonts


class SimpleCard(QFrame):
    """Ultra simple card component with no effects"""
    
    clicked = pyqtSignal()
    
    def __init__(self, title="", subtitle="", parent=None):
        super().__init__(parent)
        self.title = title
        self.subtitle = subtitle
        
        self._setup_ui()
        self._apply_styling()
    
    def _setup_ui(self):
        """Setup the card UI components"""
        self.setFrameStyle(QFrame.Shape.Box)
        self.setMinimumHeight(100)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        
        # Create layout
        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(8)
        
        if self.title:
            self.title_label = QLabel(self.title)
            self.title_label.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_H5, QFont.Weight.Bold))
            layout.addWidget(self.title_label)
        
        if self.subtitle:
            self.subtitle_label = QLabel(self.subtitle)
            self.subtitle_label.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_SMALL))
            self.subtitle_label.setWordWrap(True)
            layout.addWidget(self.subtitle_label)
        
        layout.addStretch()
    
    def _apply_styling(self):
        """Apply simple styling with no effects"""
        self.setStyleSheet(f"""
            SimpleCard {{
                background-color: {BankingColors.BACKGROUND};
                border: 1px solid {BankingColors.BORDER};
                border-radius: 8px;
            }}
            SimpleCard:hover {{
                background-color: {BankingColors.SURFACE};
            }}
        """)
    
    def mousePressEvent(self, event):
        """Handle click events"""
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit()
        super().mousePressEvent(event)


class SimpleButton(QPushButton):
    """Ultra simple button with no effects"""
    
    def __init__(self, text, variant="primary", size="medium", parent=None):
        super().__init__(text, parent)
        self.variant = variant
        self.size = size
        self.original_text = text
        self.is_loading = False
        
        self._setup_button()
    
    def _setup_button(self):
        """Setup button appearance"""
        # Set font and size
        font_sizes = {
            "small": BankingFonts.SIZE_SMALL,
            "medium": BankingFonts.SIZE_BODY,
            "large": BankingFonts.SIZE_H5
        }
        
        self.setFont(QFont(BankingFonts.FAMILY_PRIMARY, 
                          font_sizes[self.size], QFont.Weight.Normal))
        
        # Set dimensions
        height_map = {"small": 32, "medium": 40, "large": 48}
        self.setMinimumHeight(height_map[self.size])
        
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self._apply_variant_styling()
    
    def _apply_variant_styling(self):
        """Apply simple styling based on variant"""
        if self.variant == "primary":
            style = f"""
                SimpleButton {{
                    background-color: {BankingColors.PRIMARY};
                    color: white;
                    border: none;
                    border-radius: 6px;
                    padding: 8px 16px;
                    font-weight: 600;
                }}
                SimpleButton:hover {{
                    background-color: {BankingColors.PRIMARY_LIGHT};
                }}
                SimpleButton:disabled {{
                    background-color: {BankingColors.BORDER};
                    color: {BankingColors.TEXT_SECONDARY};
                }}
            """
        elif self.variant == "success":
            style = f"""
                SimpleButton {{
                    background-color: {BankingColors.SUCCESS};
                    color: white;
                    border: none;
                    border-radius: 6px;
                    padding: 8px 16px;
                    font-weight: 600;
                }}
                SimpleButton:hover {{
                    background-color: {BankingColors.SUCCESS_LIGHT};
                }}
            """
        elif self.variant == "outline":
            style = f"""
                SimpleButton {{
                    background-color: transparent;
                    color: {BankingColors.PRIMARY};
                    border: 1px solid {BankingColors.PRIMARY};
                    border-radius: 6px;
                    padding: 8px 16px;
                    font-weight: 600;
                }}
                SimpleButton:hover {{
                    background-color: {BankingColors.PRIMARY};
                    color: white;
                }}
            """
        else:
            style = f"""
                SimpleButton {{
                    background-color: {BankingColors.SECONDARY};
                    color: {BankingColors.TEXT_PRIMARY};
                    border: 1px solid {BankingColors.BORDER};
                    border-radius: 6px;
                    padding: 8px 16px;
                    font-weight: 600;
                }}
                SimpleButton:hover {{
                    background-color: {BankingColors.SECONDARY_DARK};
                }}
            """
        
        self.setStyleSheet(style)
    
    def start_loading(self, loading_text="Processing"):
        """Start loading state"""
        if self.is_loading:
            return
        
        self.is_loading = True
        self.loading_text = loading_text
        self.setEnabled(False)
        self.setText(f"{loading_text}...")
    
    def stop_loading(self):
        """Stop loading state"""
        if not self.is_loading:
            return
        
        self.is_loading = False
        self.setEnabled(True)
        self.setText(self.original_text)


class SimpleInput(QLineEdit):
    """Ultra simple input field"""
    
    def __init__(self, placeholder="", floating_label="", parent=None):
        super().__init__(parent)
        self.floating_label = floating_label
        self.setPlaceholderText(placeholder)
        self.setMinimumHeight(40)
        self.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_BODY))
        
        self.setStyleSheet(f"""
            SimpleInput {{
                background-color: {BankingColors.BACKGROUND};
                border: 1px solid {BankingColors.BORDER};
                border-radius: 6px;
                padding: 8px 12px;
                font-size: {BankingFonts.SIZE_BODY}px;
                color: {BankingColors.TEXT_PRIMARY};
            }}
            SimpleInput:focus {{
                border-color: {BankingColors.PRIMARY};
            }}
            SimpleInput::placeholder {{
                color: {BankingColors.TEXT_SECONDARY};
            }}
        """)


class SimpleStatusIndicator(QWidget):
    """Ultra simple status indicator"""
    
    def __init__(self, status="idle", text="", parent=None):
        super().__init__(parent)
        self.status = status
        self.text = text
        
        self._setup_ui()
        self._update_status_appearance()
    
    def _setup_ui(self):
        """Setup status indicator UI"""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 6, 8, 6)
        layout.setSpacing(6)
        
        # Status icon
        self.icon_label = QLabel()
        self.icon_label.setFixedSize(14, 14)
        layout.addWidget(self.icon_label)
        
        # Status text
        if self.text:
            self.text_label = QLabel(self.text)
            self.text_label.setFont(QFont(BankingFonts.FAMILY_PRIMARY, 
                                        BankingFonts.SIZE_SMALL, QFont.Weight.Normal))
            layout.addWidget(self.text_label)
    
    def _update_status_appearance(self):
        """Update appearance based on status"""
        status_config = {
            "idle": {"icon": "⚪", "color": BankingColors.TEXT_SECONDARY},
            "loading": {"icon": "🔄", "color": BankingColors.PRIMARY},
            "success": {"icon": "✅", "color": BankingColors.SUCCESS},
            "warning": {"icon": "⚠️", "color": BankingColors.WARNING},
            "error": {"icon": "❌", "color": BankingColors.DANGER},
            "online": {"icon": "🟢", "color": BankingColors.SUCCESS},
            "offline": {"icon": "🔴", "color": BankingColors.DANGER}
        }
        
        config = status_config.get(self.status, status_config["idle"])
        
        self.icon_label.setText(config["icon"])
        self.icon_label.setStyleSheet(f"color: {config['color']};")
        
        if hasattr(self, 'text_label'):
            self.text_label.setStyleSheet(f"color: {config['color']};")
        
        # Simple background
        self.setStyleSheet(f"""
            SimpleStatusIndicator {{
                background-color: {BankingColors.SURFACE};
                border: 1px solid {config['color']};
                border-radius: 6px;
            }}
        """)
    
    def set_status(self, status, text=""):
        """Update status with optional text"""
        self.status = status
        if text:
            self.text = text
            if hasattr(self, 'text_label'):
                self.text_label.setText(text)
        
        self._update_status_appearance()


class SimpleProgressBar(QWidget):
    """Ultra simple progress bar"""
    
    def __init__(self, value=0, maximum=100, animated=False, parent=None):
        super().__init__(parent)
        self.value = value
        self.maximum = maximum
        self.animated = animated
        
        self._setup_ui()
    
    def _setup_ui(self):
        """Setup progress bar UI"""
        self.setMinimumHeight(8)
        self.setMaximumHeight(8)
        
        # Create actual progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setMinimum(0)
        self.progress_bar.setMaximum(self.maximum)
        self.progress_bar.setValue(int(self.value))
        self.progress_bar.setTextVisible(False)
        
        # Simple styling
        self.progress_bar.setStyleSheet(f"""
            QProgressBar {{
                background-color: {BankingColors.BORDER};
                border: none;
                border-radius: 4px;
            }}
            QProgressBar::chunk {{
                background-color: {BankingColors.SUCCESS};
                border-radius: 4px;
            }}
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.progress_bar)
    
    def set_value(self, value):
        """Set progress value"""
        # Convert float to int to avoid type errors
        int_value = int(value) if isinstance(value, float) else value
        self.progress_bar.setValue(int_value)
        self.value = int_value


# Aliases for backwards compatibility
AnimatedCard = SimpleCard
ModernButton = SimpleButton
ModernInput = SimpleInput
StatusIndicator = SimpleStatusIndicator
ModernProgressBar = SimpleProgressBar
