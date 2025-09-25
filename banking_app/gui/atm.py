from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from PyQt6.QtCore import pyqtSignal, Qt
from PyQt6.QtGui import QFont
from banking_app.core.accounts.savings import SavingsAccount


class ATMTab(QWidget):
    balance_updated = pyqtSignal(float)

    def __init__(self) -> None:
        super().__init__()
        self.account = SavingsAccount(account_number='ATM001', owner='Demo User', balance=1000.0)
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        # ATM Header
        header = QLabel("🏧 Group 12 Bank ATM")
        header.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header.setStyleSheet("color: #2E8B57; margin: 10px;")
        layout.addWidget(header)
        
        # Balance display
        balance_group = QWidget()
        balance_layout = QVBoxLayout()
        balance_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        balance_title = QLabel("Account Balance")
        balance_title.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        balance_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        balance_layout.addWidget(balance_title)
        
        self.balance_label = QLabel(f'GHS {self.account.balance:,.2f}')
        self.balance_label.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        self.balance_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.balance_label.setStyleSheet("""
            color: #2E8B57; 
            padding: 20px; 
            border: 3px solid #2E8B57; 
            border-radius: 12px; 
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1, 
                stop:0 #f8fff8, stop:1 #e8f5e8);
            font-weight: 700;
            margin: 10px;
        """)
        balance_layout.addWidget(self.balance_label)
        
        balance_group.setLayout(balance_layout)
        layout.addWidget(balance_group)

        # Transaction section
        transaction_group = QWidget()
        transaction_layout = QVBoxLayout()
        
        # Amount input
        amount_row = QHBoxLayout()
        amount_label = QLabel('Amount (GHS):')
        amount_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        amount_row.addWidget(amount_label)
        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText('0.00')
        self.amount_input.setMinimumHeight(35)
        self.amount_input.setStyleSheet("border: 1px solid #cccccc; border-radius: 3px; padding: 5px;")
        amount_row.addWidget(self.amount_input)
        transaction_layout.addLayout(amount_row)

        # Action buttons
        btn_row = QHBoxLayout()
        deposit_btn = QPushButton('💰 Deposit')
        withdraw_btn = QPushButton('💸 Withdraw')
        
        # Style buttons with professional look
        button_style = """
            QPushButton {
                background-color: #2E8B57;
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: 600;
                font-size: 16px;
                padding: 15px 25px;
                min-height: 50px;
            }
            QPushButton:hover {
                background-color: #28a745;
            }
            QPushButton:pressed {
                background-color: #1e7e34;
            }
        """
        
        deposit_btn.setStyleSheet(button_style)
        withdraw_btn.setStyleSheet(button_style)
        
        deposit_btn.clicked.connect(self._on_deposit)
        withdraw_btn.clicked.connect(self._on_withdraw)
        btn_row.addWidget(deposit_btn)
        btn_row.addWidget(withdraw_btn)
        transaction_layout.addLayout(btn_row)
        
        transaction_group.setLayout(transaction_layout)
        layout.addWidget(transaction_group)

        self.setLayout(layout)
        self.balance_updated.connect(self._on_balance_updated)

    def _parse_amount(self) -> float:
        try:
            return float(self.amount_input.text())
        except ValueError:
            return 0.0

    def _on_deposit(self) -> None:
        amount = self._parse_amount()
        if amount <= 0:
            QMessageBox.warning(self, 'Invalid Amount', 'Please enter a valid amount greater than 0')
            return
            
        try:
            self.account.deposit(amount)
            self.balance_updated.emit(self.account.balance)
            QMessageBox.information(self, 'Deposit Successful', f'Successfully deposited GHS {amount:.2f}')
            self.amount_input.clear()
        except Exception as exc:  # noqa: BLE001
            QMessageBox.critical(self, 'Deposit Error', str(exc))

    def _on_withdraw(self) -> None:
        amount = self._parse_amount()
        if amount <= 0:
            QMessageBox.warning(self, 'Invalid Amount', 'Please enter a valid amount greater than 0')
            return
            
        try:
            self.account.withdraw(amount)
            self.balance_updated.emit(self.account.balance)
            QMessageBox.information(self, 'Withdrawal Successful', f'Successfully withdrew GHS {amount:.2f}')
            self.amount_input.clear()
        except Exception as exc:  # noqa: BLE001
            QMessageBox.critical(self, 'Withdrawal Error', str(exc))

    def _on_balance_updated(self, new_balance: float) -> None:
        self.balance_label.setText(f'GHS {new_balance:,.2f}')
