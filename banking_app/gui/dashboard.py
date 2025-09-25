from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                            QPushButton, QTableWidget, QTableWidgetItem, 
                            QGroupBox, QGridLayout, QProgressBar, QTextEdit)
from PyQt6.QtCore import Qt, QTimer, pyqtSignal
from PyQt6.QtGui import QFont
from .design_system import (ProfessionalButton, ProfessionalLabel, 
                           BankingColors, BankingFonts, ProfessionalGroupBox, 
                           ProfessionalTable)
from .simple_components import SimpleCard as AnimatedCard
from banking_app.core.accounts.savings import SavingsAccount
from banking_app.core.accounts.checking import CheckingAccount
from banking_app.core.accounts.credit import CreditAccount
from banking_app.core.loans.loan import LoanManager
from banking_app.core.transfers.transfer import TransferManager
from banking_app.core.security.fraud import SecurityManager
from banking_app.core.investments.portfolio import Portfolio
from banking_app.core.auth.user_manager import User


class AccountSummaryWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.accounts = {
            'Savings': SavingsAccount('SAV001', 'John Doe', 15000.0),
            'Checking': CheckingAccount('CHK001', 'John Doe', 5000.0),
            'Credit': CreditAccount('CRD001', 'John Doe', 0.0)
        }
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        layout.setSpacing(20)
        
        # Professional title
        title = ProfessionalLabel("Account Summary", variant="h2", color="primary")
        layout.addWidget(title)
        
        # Modern account cards grid
        grid = QGridLayout()
        grid.setSpacing(20)
        
        for i, (account_type, account) in enumerate(self.accounts.items()):
            # Create professional card for each account
            card = AnimatedCard(title="", subtitle="")
            # Don't create a new layout - use the existing one from AnimatedCard
            card_layout = card.layout()
            card_layout.setSpacing(12)
            
            # Account type header
            type_label = ProfessionalLabel(account_type, variant="h4", color="primary")
            card_layout.addWidget(type_label)
            
            # Balance amount - prominent display
            balance_label = ProfessionalLabel(f"${account.balance:,.2f}", variant="h2", color="success")
            card_layout.addWidget(balance_label)
            
            # Account number
            account_label = ProfessionalLabel(f"Account: {account.account_number}", variant="small", color="secondary")
            card_layout.addWidget(account_label)
            
            # Interest rate if available
            if hasattr(account, 'INTEREST_RATE'):
                rate_label = ProfessionalLabel(f"Rate: {account.INTEREST_RATE:.2%}", variant="small", color="success")
                card_layout.addWidget(rate_label)
            
            # Quick action button
            action_btn = ProfessionalButton(f"Manage {account_type}", variant="outline")
            card_layout.addWidget(action_btn)
            
            # Position cards in grid
            grid.addWidget(card, 0, i)
        
        layout.addLayout(grid)
        self.setLayout(layout)


class QuickActionsWidget(QWidget):
    action_clicked = pyqtSignal(str)  # Emits action name
    
    def __init__(self):
        super().__init__()
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        layout.setSpacing(20)
        
        # Professional title
        title = ProfessionalLabel("Quick Actions", variant="h2", color="primary")
        layout.addWidget(title)
        
        # Professional action buttons in cards
        button_layout = QGridLayout()
        button_layout.setSpacing(15)
        
        actions = [
            ("💸 Transfer Money", "Transfer funds between accounts", "transfers"),
            ("📄 Pay Bills", "Pay utility and service bills", "bills"), 
            ("💰 Apply for Loan", "Submit loan application", "loans"),
            ("📊 View Statements", "Download account statements", "statements"),
            ("🔐 Security Alerts", "Check security notifications", "security"),
            ("📈 Investment Portfolio", "View investment holdings", "investments")
        ]
        
        for i, (action, description, action_id) in enumerate(actions):
            # Create card for each action
            action_card = AnimatedCard(title="", subtitle="")
            action_card.setFixedHeight(120)
            # Don't create a new layout - use the existing one from AnimatedCard
            card_layout = action_card.layout()
            card_layout.setSpacing(8)
            
            # Action button
            btn = ProfessionalButton(action, variant="primary")
            btn.setToolTip(description)
            btn.setMinimumHeight(50)
            btn.clicked.connect(lambda checked, aid=action_id: self.action_clicked.emit(aid))
            card_layout.addWidget(btn)
            
            # Description
            desc_label = ProfessionalLabel(description, variant="small", color="secondary")
            card_layout.addWidget(desc_label)
            
            # Position in grid (2 columns)
            row = i // 2
            col = i % 2
            button_layout.addWidget(action_card, row, col)
        
        layout.addLayout(button_layout)
        self.setLayout(layout)


class RecentActivityWidget(QWidget):
    def __init__(self):
        super().__init__()
        self._init_ui()
        self._load_sample_data()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        title = QLabel("Recent Activity")
        title.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        layout.addWidget(title)
        
        self.activity_table = QTableWidget()
        self.activity_table.setColumnCount(4)
        self.activity_table.setHorizontalHeaderLabels([
            "Date", "Description", "Amount", "Account"
        ])
        self.activity_table.setMaximumHeight(200)
        layout.addWidget(self.activity_table)
        
        self.setLayout(layout)

    def _load_sample_data(self) -> None:
        sample_data = [
            ("2024-01-15", "ATM Withdrawal", "-$100.00", "Checking"),
            ("2024-01-14", "Direct Deposit", "+$3,500.00", "Checking"),
            ("2024-01-13", "Bill Payment - Electric", "-$85.50", "Checking"),
            ("2024-01-12", "Transfer to Savings", "-$500.00", "Checking"),
            ("2024-01-12", "Transfer to Savings", "+$500.00", "Savings"),
            ("2024-01-11", "Credit Card Payment", "-$250.00", "Credit"),
        ]
        
        self.activity_table.setRowCount(len(sample_data))
        
        for row, (date, desc, amount, account) in enumerate(sample_data):
            self.activity_table.setItem(row, 0, QTableWidgetItem(date))
            self.activity_table.setItem(row, 1, QTableWidgetItem(desc))
            self.activity_table.setItem(row, 2, QTableWidgetItem(amount))
            self.activity_table.setItem(row, 3, QTableWidgetItem(account))


class FinancialHealthWidget(QWidget):
    def __init__(self):
        super().__init__()
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        title = QLabel("Financial Health")
        title.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        layout.addWidget(title)
        
        # Credit score
        credit_group = QGroupBox("Credit Score")
        credit_layout = QVBoxLayout()
        
        self.credit_score = QLabel("720")
        self.credit_score.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        self.credit_score.setAlignment(Qt.AlignmentFlag.AlignCenter)
        credit_layout.addWidget(self.credit_score)
        
        self.credit_progress = QProgressBar()
        self.credit_progress.setRange(300, 850)
        self.credit_progress.setValue(720)
        credit_layout.addWidget(self.credit_progress)
        
        credit_group.setLayout(credit_layout)
        layout.addWidget(credit_group)
        
        # Monthly budget
        budget_group = QGroupBox("Monthly Budget")
        budget_layout = QVBoxLayout()
        
        budget_items = [
            ("Income", 5000, 5000),
            ("Housing", 1500, 1200),
            ("Food", 600, 450),
            ("Transportation", 400, 350),
            ("Entertainment", 300, 200),
            ("Savings", 1000, 1200)
        ]
        
        for item, budgeted, spent in budget_items:
            item_layout = QHBoxLayout()
            item_layout.addWidget(QLabel(item))
            
            progress = QProgressBar()
            progress.setRange(0, budgeted)
            progress.setValue(min(spent, budgeted))
            if spent > budgeted:
                progress.setStyleSheet("QProgressBar::chunk { background-color: red; }")
            
            item_layout.addWidget(progress)
            item_layout.addWidget(QLabel(f"${spent}/${budgeted}"))
            
            budget_layout.addLayout(item_layout)
        
        budget_group.setLayout(budget_layout)
        layout.addWidget(budget_group)
        
        self.setLayout(layout)


class AlertsWidget(QWidget):
    def __init__(self):
        super().__init__()
        self._init_ui()
        self._load_sample_alerts()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        title = QLabel("Security Alerts")
        title.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        layout.addWidget(title)
        
        self.alerts_text = QTextEdit()
        self.alerts_text.setReadOnly(True)
        self.alerts_text.setMaximumHeight(150)
        layout.addWidget(self.alerts_text)
        
        self.setLayout(layout)

    def _load_sample_alerts(self) -> None:
        alerts = [
            "✓ No security alerts - All accounts secure",
            "ℹ Monthly statement available for download",
            "ℹ Credit card payment due in 5 days",
            "ℹ New login detected from mobile device"
        ]
        
        self.alerts_text.setText("\n".join(alerts))


class DashboardTab(QWidget):
    navigate_to_tab = pyqtSignal(str)  # Emits tab name to navigate to
    
    def __init__(self, user: User = None):
        super().__init__()
        self.user = user
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        # Welcome message with user info
        if self.user:
            welcome_text = f"Welcome back, {self.user.full_name}!"
            subtitle = f"Managing your accounts at Group 12 Bank"
        else:
            welcome_text = "Welcome to Group 12 Bank"
            subtitle = "Your trusted banking partner in Ghana"
            
        welcome = QLabel(welcome_text)
        welcome.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        welcome.setAlignment(Qt.AlignmentFlag.AlignCenter)
        welcome.setStyleSheet("color: #2E8B57; margin: 10px;")
        layout.addWidget(welcome)
        
        subtitle_label = QLabel(subtitle)
        subtitle_label.setFont(QFont("Arial", 12))
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle_label.setStyleSheet("color: #666; margin-bottom: 20px;")
        layout.addWidget(subtitle_label)
        
        # Main dashboard grid
        main_layout = QGridLayout()
        
        # Top row
        main_layout.addWidget(AccountSummaryWidget(), 0, 0, 1, 2)
        quick_actions = QuickActionsWidget()
        quick_actions.action_clicked.connect(self._handle_action_click)
        main_layout.addWidget(quick_actions, 0, 2)
        
        # Middle row
        main_layout.addWidget(RecentActivityWidget(), 1, 0, 1, 2)
        main_layout.addWidget(FinancialHealthWidget(), 1, 2)
        
        # Bottom row
        main_layout.addWidget(AlertsWidget(), 2, 0, 1, 3)
        
        layout.addLayout(main_layout)
        self.setLayout(layout)

    def _handle_action_click(self, action: str) -> None:
        # Map action IDs to tab names
        action_map = {
            "transfers": "Transfers & Bill Pay",
            "bills": "Transfers & Bill Pay", 
            "loans": "Loans",
            "statements": "Online Banking",
            "security": "Security",
            "investments": "Online Banking"
        }
        
        tab_name = action_map.get(action, "Online Banking")
        self.navigate_to_tab.emit(tab_name)
