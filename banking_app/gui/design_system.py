"""
Group 12 Bank - Unified Design System
Professional UI/UX Components and Styling - Deployment Ready Version
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                            QLineEdit, QPushButton, QFrame, QGroupBox,
                            QScrollArea, QComboBox,
                            QCheckBox, QTableWidget, QTableWidgetItem,
                            QTextEdit, QProgressBar, QSpinBox, QDoubleSpinBox)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QColor, QPalette


class BankingColors:
    """Professional banking color palette"""
    PRIMARY = "#1e3a5f"           # Dark Navy Blue
    PRIMARY_LIGHT = "#2c5aa0"     # Medium Blue  
    PRIMARY_DARK = "#0f1d3e"      # Very Dark Blue
    
    SECONDARY = "#f8f9fa"         # Light Gray
    SECONDARY_DARK = "#e9ecef"    # Medium Gray
    
    SUCCESS = "#28a745"           # Green
    SUCCESS_LIGHT = "#34ce57"     # Light Green
    SUCCESS_DARK = "#1e7e34"      # Dark Green
    
    WARNING = "#ffc107"           # Amber
    WARNING_LIGHT = "#ffcd39"     # Light Amber
    WARNING_DARK = "#d39e00"      # Dark Amber
    
    DANGER = "#dc3545"            # Red
    DANGER_LIGHT = "#e4606d"      # Light Red
    DANGER_DARK = "#bd2130"       # Dark Red
    
    ACCENT = "#17a2b8"            # Teal
    ACCENT_LIGHT = "#3dd5f3"      # Light Teal
    ACCENT_DARK = "#138496"       # Dark Teal
    
    TEXT_PRIMARY = "#212529"      # Dark Gray
    TEXT_SECONDARY = "#6c757d"    # Medium Gray
    TEXT_MUTED = "#adb5bd"        # Light Gray
    TEXT_DISABLED = "#adb5bd"     # Disabled Text
    
    BACKGROUND = "#ffffff"        # White
    BACKGROUND_LIGHT = "#fafbfc"  # Very Light Background
    SURFACE = "#f8f9fa"          # Very Light Gray
    BORDER = "#dee2e6"           # Border Gray
    
    # Additional colors
    DISABLED = "#e9ecef"          # Disabled Background
    ERROR = "#dc3545"             # Error Red
    INFO = "#17a2b8"              # Info Blue


class BankingFonts:
    """Professional typography system"""
    FAMILY_PRIMARY = "Segoe UI"
    FAMILY_SECONDARY = "Arial"
    FAMILY_MONO = "Consolas"
    
    # Font sizes
    SIZE_HERO = 32
    SIZE_H1 = 28
    SIZE_H2 = 24
    SIZE_H3 = 20
    SIZE_H4 = 18
    SIZE_H5 = 16
    SIZE_HEADING = 20
    SIZE_BODY = 14
    SIZE_SMALL = 12
    SIZE_CAPTION = 10


class BankingSpacing:
    """Consistent spacing system"""
    XS = 4
    SMALL = 8
    SM = 8
    MEDIUM = 16
    MD = 16
    LARGE = 24
    LG = 24
    XL = 32
    XXL = 48
    XXXL = 64


class ModernCard(QFrame):
    """Professional card component with consistent styling - No graphics effects"""
    
    def __init__(self, elevation="medium", padding="medium"):
        super().__init__()
        self.setFrameStyle(QFrame.Shape.NoFrame)
        
        # Set padding
        padding_values = {
            "small": BankingSpacing.MD,
            "medium": BankingSpacing.LG,
            "large": BankingSpacing.XL
        }
        p = padding_values.get(padding, BankingSpacing.LG)
        
        # Base styling with subtle border instead of shadow
        border_style = "2px solid" if elevation == "high" else "1px solid"
        border_color = BankingColors.PRIMARY_LIGHT if elevation == "high" else BankingColors.BORDER
        
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {BankingColors.BACKGROUND};
                border: {border_style} {border_color};
                border-radius: 12px;
                padding: {p}px;
            }}
            QFrame:hover {{
                border-color: {BankingColors.PRIMARY_LIGHT};
            }}
        """)


class ProfessionalButton(QPushButton):
    """Professional button component with variants - No graphics effects"""
    
    def __init__(self, text, variant="primary", size="medium"):
        super().__init__(text)
        self.variant = variant
        self.size = size
        
        # Set size
        size_configs = {
            "small": (36, BankingFonts.SIZE_SMALL),
            "medium": (48, BankingFonts.SIZE_BODY),
            "large": (56, BankingFonts.SIZE_H5)
        }
        
        height, font_size = size_configs.get(size, size_configs["medium"])
        self.setMinimumHeight(height)
        self.setFont(QFont(BankingFonts.FAMILY_PRIMARY, font_size, QFont.Weight.DemiBold))
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        
        # Apply variant styling
        self._apply_variant_style()
    
    def _apply_variant_style(self):
        """Apply styling based on button variant"""
        if self.variant == "primary":
            self.setStyleSheet(f"""
                QPushButton {{
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                        stop:0 {BankingColors.PRIMARY}, stop:1 {BankingColors.PRIMARY_DARK});
                    color: white;
                    border: none;
                    border-radius: 8px;
                    padding: 0 {BankingSpacing.LG}px;
                    font-weight: 600;
                    letter-spacing: 0.3px;
                }}
                QPushButton:hover {{
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                        stop:0 {BankingColors.PRIMARY_LIGHT}, stop:1 {BankingColors.PRIMARY});
                }}
                QPushButton:pressed {{
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                        stop:0 {BankingColors.PRIMARY_DARK}, stop:1 #0a1325);
                }}
                QPushButton:disabled {{
                    background: {BankingColors.TEXT_MUTED};
                    color: {BankingColors.SECONDARY};
                }}
            """)
        elif self.variant == "secondary":
            self.setStyleSheet(f"""
                QPushButton {{
                    background-color: {BankingColors.SECONDARY};
                    color: {BankingColors.TEXT_PRIMARY};
                    border: 2px solid {BankingColors.BORDER};
                    border-radius: 8px;
                    padding: 0 {BankingSpacing.LG}px;
                    font-weight: 600;
                }}
                QPushButton:hover {{
                    background-color: {BankingColors.SECONDARY_DARK};
                    border-color: {BankingColors.TEXT_MUTED};
                }}
                QPushButton:pressed {{
                    background-color: {BankingColors.BORDER};
                    border-color: {BankingColors.TEXT_SECONDARY};
                }}
            """)
        elif self.variant == "success":
            self.setStyleSheet(f"""
                QPushButton {{
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                        stop:0 {BankingColors.SUCCESS}, stop:1 {BankingColors.SUCCESS_DARK});
                    color: white;
                    border: none;
                    border-radius: 8px;
                    padding: 0 {BankingSpacing.LG}px;
                    font-weight: 600;
                }}
                QPushButton:hover {{
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                        stop:0 {BankingColors.SUCCESS_LIGHT}, stop:1 {BankingColors.SUCCESS});
                }}
                QPushButton:pressed {{
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                        stop:0 {BankingColors.SUCCESS_DARK}, stop:1 #155724);
                }}
            """)
        elif self.variant == "danger":
            self.setStyleSheet(f"""
                QPushButton {{
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                        stop:0 {BankingColors.DANGER}, stop:1 {BankingColors.DANGER_DARK});
                    color: white;
                    border: none;
                    border-radius: 8px;
                    padding: 0 {BankingSpacing.LG}px;
                    font-weight: 600;
                }}
                QPushButton:hover {{
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                        stop:0 {BankingColors.DANGER_LIGHT}, stop:1 {BankingColors.DANGER});
                }}
                QPushButton:pressed {{
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                        stop:0 {BankingColors.DANGER_DARK}, stop:1 #a71e2a);
                }}
            """)


class ProfessionalInput(QLineEdit):
    """Professional input field with consistent styling"""
    
    def __init__(self, placeholder="", icon=None, is_password=False):
        super().__init__()
        self.setPlaceholderText(placeholder)
        self.setMinimumHeight(48)
        self.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_BODY))
        
        if is_password:
            self.setEchoMode(QLineEdit.EchoMode.Password)
        
        # Professional styling
        self.setStyleSheet(f"""
            QLineEdit {{
                background-color: {BankingColors.BACKGROUND};
                border: 2px solid {BankingColors.BORDER};
                border-radius: 8px;
                padding: 12px 16px;
                font-size: {BankingFonts.SIZE_BODY}px;
                color: {BankingColors.TEXT_PRIMARY};
                selection-background-color: {BankingColors.PRIMARY};
                selection-color: white;
            }}
            QLineEdit:focus {{
                border-color: {BankingColors.PRIMARY};
                background-color: {BankingColors.BACKGROUND};
            }}
            QLineEdit:hover {{
                border-color: {BankingColors.TEXT_MUTED};
            }}
            QLineEdit::placeholder {{
                color: {BankingColors.TEXT_SECONDARY};
            }}
        """)


class ProfessionalLabel(QLabel):
    """Professional label component with typography variants"""
    
    def __init__(self, text, variant="body", color="primary"):
        super().__init__(text)
        
        # Typography variants
        font_configs = {
            "hero": (BankingFonts.SIZE_HERO, QFont.Weight.ExtraBold),
            "h1": (BankingFonts.SIZE_H1, QFont.Weight.Bold),
            "h2": (BankingFonts.SIZE_H2, QFont.Weight.Bold),
            "h3": (BankingFonts.SIZE_H3, QFont.Weight.DemiBold),
            "h4": (BankingFonts.SIZE_H4, QFont.Weight.DemiBold),
            "h5": (BankingFonts.SIZE_H5, QFont.Weight.Medium),
            "body": (BankingFonts.SIZE_BODY, QFont.Weight.Normal),
            "small": (BankingFonts.SIZE_SMALL, QFont.Weight.Normal),
            "caption": (BankingFonts.SIZE_CAPTION, QFont.Weight.Normal)
        }
        
        size, weight = font_configs.get(variant, font_configs["body"])
        self.setFont(QFont(BankingFonts.FAMILY_PRIMARY, size, weight))
        
        # Color variants
        color_map = {
            "primary": BankingColors.TEXT_PRIMARY,
            "secondary": BankingColors.TEXT_SECONDARY,
            "muted": BankingColors.TEXT_MUTED,
            "success": BankingColors.SUCCESS,
            "warning": BankingColors.WARNING,
            "danger": BankingColors.DANGER,
            "accent": BankingColors.ACCENT
        }
        
        text_color = color_map.get(color, BankingColors.TEXT_PRIMARY)
        self.setStyleSheet(f"color: {text_color};")


class ProfessionalGroupBox(QGroupBox):
    """Professional group box with consistent styling"""
    
    def __init__(self, title):
        super().__init__(title)
        self.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_H5, QFont.Weight.DemiBold))
        
        self.setStyleSheet(f"""
            QGroupBox {{
                color: {BankingColors.PRIMARY};
                border: 2px solid {BankingColors.BORDER};
                border-radius: 12px;
                margin-top: 12px;
                padding-top: 20px;
                background-color: {BankingColors.SURFACE};
                font-weight: 600;
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                left: 16px;
                padding: 0 8px 0 8px;
                background-color: {BankingColors.BACKGROUND};
                border-radius: 4px;
            }}
        """)


class ProfessionalTable(QTableWidget):
    """Professional table component with consistent styling"""
    
    def __init__(self):
        super().__init__()
        
        self.setStyleSheet(f"""
            QTableWidget {{
                border: 2px solid {BankingColors.BORDER};
                border-radius: 8px;
                background-color: {BankingColors.BACKGROUND};
                color: {BankingColors.TEXT_PRIMARY};
                gridline-color: {BankingColors.BORDER};
                selection-background-color: {BankingColors.SURFACE};
                selection-color: {BankingColors.PRIMARY};
                font-size: {BankingFonts.SIZE_BODY}px;
            }}
            QTableWidget::item {{
                padding: 12px 8px;
                border-bottom: 1px solid {BankingColors.BORDER};
            }}
            QTableWidget::item:selected {{
                background-color: {BankingColors.SURFACE};
                color: {BankingColors.PRIMARY};
            }}
            QTableWidget::item:hover {{
                background-color: rgba(30, 58, 95, 0.05);
            }}
            QHeaderView::section {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 {BankingColors.SURFACE}, stop:1 {BankingColors.SECONDARY_DARK});
                color: {BankingColors.TEXT_PRIMARY};
                padding: 12px 8px;
                border: none;
                font-weight: 600;
                font-size: {BankingFonts.SIZE_BODY}px;
            }}
            QHeaderView::section:first {{
                border-top-left-radius: 8px;
            }}
            QHeaderView::section:last {{
                border-top-right-radius: 8px;
            }}
        """)


class ProfessionalComboBox(QComboBox):
    """Professional combo box with consistent styling"""
    
    def __init__(self):
        super().__init__()
        self.setMinimumHeight(48)
        self.setFont(QFont(BankingFonts.FAMILY_PRIMARY, BankingFonts.SIZE_BODY))
        
        self.setStyleSheet(f"""
            QComboBox {{
                background-color: {BankingColors.BACKGROUND};
                border: 2px solid {BankingColors.BORDER};
                border-radius: 8px;
                padding: 12px 16px;
                color: {BankingColors.TEXT_PRIMARY};
                font-size: {BankingFonts.SIZE_BODY}px;
                selection-background-color: {BankingColors.PRIMARY};
                selection-color: white;
            }}
            QComboBox:focus {{
                border-color: {BankingColors.PRIMARY};
            }}
            QComboBox:hover {{
                border-color: {BankingColors.TEXT_MUTED};
            }}
            QComboBox::drop-down {{
                border: none;
                width: 32px;
                background: transparent;
            }}
            QComboBox::down-arrow {{
                image: none;
                border-left: 6px solid transparent;
                border-right: 6px solid transparent;
                border-top: 6px solid {BankingColors.TEXT_SECONDARY};
                margin-right: 12px;
            }}
            QComboBox::down-arrow:hover {{
                border-top-color: {BankingColors.PRIMARY};
            }}
            QComboBox QAbstractItemView {{
                border: 2px solid {BankingColors.BORDER};
                border-radius: 8px;
                background-color: {BankingColors.BACKGROUND};
                selection-background-color: {BankingColors.SURFACE};
                selection-color: {BankingColors.PRIMARY};
                padding: 4px;
                font-size: {BankingFonts.SIZE_BODY}px;
            }}
            QComboBox QAbstractItemView::item {{
                padding: 8px 12px;
                border-radius: 4px;
                margin: 2px;
            }}
            QComboBox QAbstractItemView::item:hover {{
                background-color: {BankingColors.SURFACE};
                color: {BankingColors.PRIMARY};
            }}
        """)


class ProfessionalScrollArea(QScrollArea):
    """Professional scroll area with custom scrollbars"""
    
    def __init__(self):
        super().__init__()
        self.setWidgetResizable(True)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        
        self.setStyleSheet(f"""
            QScrollArea {{
                border: none;
                background: transparent;
            }}
            QScrollBar:vertical {{
                border: none;
                background: {BankingColors.SURFACE};
                width: 12px;
                border-radius: 6px;
                margin: 0;
            }}
            QScrollBar::handle:vertical {{
                background: {BankingColors.TEXT_MUTED};
                border-radius: 6px;
                min-height: 30px;
                margin: 2px;
            }}
            QScrollBar::handle:vertical:hover {{
                background: {BankingColors.TEXT_SECONDARY};
            }}
            QScrollBar::handle:vertical:pressed {{
                background: {BankingColors.PRIMARY};
            }}
            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
            QScrollBar::add-page:vertical,
            QScrollBar::sub-page:vertical {{
                background: none;
            }}
        """)


def get_main_window_style():
    """Get the main window stylesheet"""
    return f"""
        QMainWindow {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 {BankingColors.SURFACE}, stop:1 {BankingColors.SECONDARY_DARK});
            font-family: '{BankingFonts.FAMILY_PRIMARY}', Arial, sans-serif;
        }}
        
        /* Tab Widget Styling */
        QTabWidget::pane {{
            border: none;
            background: transparent;
            border-radius: 12px;
            margin-top: 0px;
        }}
        
        QTabBar::tab {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {BankingColors.BACKGROUND}, stop:1 {BankingColors.SURFACE});
            color: {BankingColors.TEXT_PRIMARY};
            padding: 16px 28px;
            margin-right: 2px;
            border-top-left-radius: 12px;
            border-top-right-radius: 12px;
            font-weight: 600;
            font-size: {BankingFonts.SIZE_BODY}px;
            min-width: 120px;
            border: 2px solid {BankingColors.BORDER};
            border-bottom: none;
        }}
        
        QTabBar::tab:selected {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {BankingColors.PRIMARY}, stop:1 {BankingColors.PRIMARY_DARK});
            color: white;
            border-color: {BankingColors.PRIMARY};
            font-weight: 700;
        }}
        
        QTabBar::tab:hover:!selected {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {BankingColors.PRIMARY_LIGHT}, stop:1 {BankingColors.PRIMARY});
            color: white;
            border-color: {BankingColors.PRIMARY_LIGHT};
        }}
        
        QTabBar::tab:first {{
            margin-left: 16px;
        }}
        
        QTabBar::tab:last {{
            margin-right: 16px;
        }}
    """


def get_global_stylesheet():
    """Get the global application stylesheet"""
    return f"""
        * {{
            font-family: '{BankingFonts.FAMILY_PRIMARY}', 'Arial', sans-serif;
        }}
        
        QWidget {{
            background-color: {BankingColors.BACKGROUND};
            color: {BankingColors.TEXT_PRIMARY};
        }}
        
        /* Progress Bar */
        QProgressBar {{
            border: 2px solid {BankingColors.BORDER};
            border-radius: 6px;
            background-color: {BankingColors.SURFACE};
            text-align: center;
            font-weight: 600;
            font-size: {BankingFonts.SIZE_SMALL}px;
            color: {BankingColors.TEXT_PRIMARY};
        }}
        
        QProgressBar::chunk {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {BankingColors.SUCCESS}, stop:1 {BankingColors.SUCCESS_LIGHT});
            border-radius: 4px;
            margin: 1px;
        }}
        
        /* Spin Boxes */
        QSpinBox, QDoubleSpinBox {{
            background-color: {BankingColors.BACKGROUND};
            border: 2px solid {BankingColors.BORDER};
            border-radius: 8px;
            padding: 8px 12px;
            color: {BankingColors.TEXT_PRIMARY};
            font-size: {BankingFonts.SIZE_BODY}px;
            selection-background-color: {BankingColors.PRIMARY};
            selection-color: white;
        }}
        
        QSpinBox:focus, QDoubleSpinBox:focus {{
            border-color: {BankingColors.PRIMARY};
        }}
        
        QSpinBox:hover, QDoubleSpinBox:hover {{
            border-color: {BankingColors.TEXT_MUTED};
        }}
        
        /* Text Edit */
        QTextEdit {{
            background-color: {BankingColors.BACKGROUND};
            border: 2px solid {BankingColors.BORDER};
            border-radius: 8px;
            padding: 12px;
            color: {BankingColors.TEXT_PRIMARY};
            font-size: {BankingFonts.SIZE_BODY}px;
            selection-background-color: {BankingColors.PRIMARY};
            selection-color: white;
        }}
        
        QTextEdit:focus {{
            border-color: {BankingColors.PRIMARY};
        }}
        
        QTextEdit:hover {{
            border-color: {BankingColors.TEXT_MUTED};
        }}
        
        /* Check Box */
        QCheckBox {{
            color: {BankingColors.TEXT_PRIMARY};
            font-size: {BankingFonts.SIZE_BODY}px;
            spacing: 8px;
        }}
        
        QCheckBox::indicator {{
            width: 20px;
            height: 20px;
            border: 2px solid {BankingColors.BORDER};
            border-radius: 4px;
            background-color: {BankingColors.BACKGROUND};
        }}
        
        QCheckBox::indicator:hover {{
            border-color: {BankingColors.PRIMARY};
        }}
        
        QCheckBox::indicator:checked {{
            background-color: {BankingColors.PRIMARY};
            border-color: {BankingColors.PRIMARY};
        }}
        
        QCheckBox::indicator:checked:hover {{
            background-color: {BankingColors.PRIMARY_LIGHT};
            border-color: {BankingColors.PRIMARY_LIGHT};
        }}
        
        /* Menu Bar */
        QMenuBar {{
            background-color: {BankingColors.SURFACE};
            color: {BankingColors.TEXT_PRIMARY};
            border: none;
            font-size: {BankingFonts.SIZE_BODY}px;
            font-weight: 600;
        }}
        
        QMenuBar::item {{
            padding: 8px 16px;
            background: transparent;
            border-radius: 4px;
        }}
        
        QMenuBar::item:selected {{
            background-color: {BankingColors.PRIMARY};
            color: white;
        }}
        
        QMenu {{
            background-color: {BankingColors.BACKGROUND};
            border: 2px solid {BankingColors.BORDER};
            border-radius: 8px;
            padding: 4px;
        }}
        
        QMenu::item {{
            padding: 8px 16px;
            border-radius: 4px;
            font-size: {BankingFonts.SIZE_BODY}px;
        }}
        
        QMenu::item:selected {{
            background-color: {BankingColors.PRIMARY};
            color: white;
        }}
    """


def get_tab_widget_style():
    """Professional tab widget styling"""
    return f"""
        QTabWidget::pane {{
            border: 1px solid {BankingColors.BORDER};
            background-color: {BankingColors.BACKGROUND};
            border-radius: 12px;
            margin-top: 8px;
        }}
        
        QTabBar::tab {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {BankingColors.SURFACE}, stop:1 {BankingColors.BACKGROUND});
            color: {BankingColors.TEXT_SECONDARY};
            padding: {BankingSpacing.MD}px {BankingSpacing.LG}px;
            margin-right: 2px;
            border-top-left-radius: 12px;
            border-top-right-radius: 12px;
            font-family: {BankingFonts.FAMILY_PRIMARY};
            font-weight: 500;
            font-size: {BankingFonts.SIZE_BODY}px;
            min-width: 140px;
            border: 1px solid {BankingColors.BORDER};
            border-bottom: none;
        }}
        
        QTabBar::tab:selected {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {BankingColors.PRIMARY}, stop:1 {BankingColors.PRIMARY_DARK});
            color: {BankingColors.BACKGROUND};
            font-weight: 600;
            border-color: {BankingColors.PRIMARY};
            margin-bottom: -1px;
        }}
        
        QTabBar::tab:hover:!selected {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {BankingColors.PRIMARY_LIGHT}, stop:1 {BankingColors.PRIMARY});
            color: {BankingColors.BACKGROUND};
            border-color: {BankingColors.PRIMARY_LIGHT};
        }}
    """


def get_header_style():
    """Professional header styling"""
    return f"""
        QWidget {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {BankingColors.PRIMARY}, stop:1 {BankingColors.PRIMARY_LIGHT});
            border-bottom: 2px solid {BankingColors.PRIMARY_DARK};
        }}
    """


def get_footer_style():
    """Professional footer styling"""
    return f"""
        QWidget {{
            background-color: {BankingColors.SURFACE};
            border-top: 1px solid {BankingColors.BORDER};
        }}
        QLabel {{
            color: {BankingColors.TEXT_SECONDARY};
        }}
    """