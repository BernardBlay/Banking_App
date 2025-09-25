from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QListWidget, QHBoxLayout, QLineEdit, QMessageBox
from PyQt6.QtCore import QTimer, Qt
from PyQt6.QtGui import QFont
from banking_app.core.accounts.savings import SavingsAccount
from banking_app.core.fx.fx import convert


class OnlineBankingTab(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.account = SavingsAccount(account_number='WEB001', owner='Web User', balance=500.0)
        self.account.subscribe(lambda tx: self.refresh())
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        # Header
        header = QLabel("💻 Group 12 Bank Online Banking")
        header.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header.setStyleSheet("color: #2E8B57; margin: 10px;")
        layout.addWidget(header)
        
        # Balance display
        self.balance_label = QLabel(f'Account Balance: GHS {self.account.balance:,.2f}')
        self.balance_label.setFont(QFont("Arial", 14, QFont.Weight.Bold))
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
        layout.addWidget(self.balance_label)

        # Transactions section
        tx_label = QLabel('Recent Transactions')
        tx_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        layout.addWidget(tx_label)
        
        self.tx_list = QListWidget()
        self.tx_list.setMaximumHeight(200)
        layout.addWidget(self.tx_list)

        refresh_btn = QPushButton('🔄 Refresh Transactions')
        refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: #2E8B57;
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: 600;
                font-size: 14px;
                padding: 12px 20px;
                min-height: 20px;
            }
            QPushButton:hover {
                background-color: #28a745;
            }
            QPushButton:pressed {
                background-color: #1e7e34;
            }
        """)
        refresh_btn.clicked.connect(self.refresh)
        layout.addWidget(refresh_btn)

        # FX conversion section
        fx_label = QLabel('Currency Converter')
        fx_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        layout.addWidget(fx_label)
        
        fx_row = QHBoxLayout()
        fx_row.addWidget(QLabel('Convert GHS to:'))
        self.ccy_input = QLineEdit()
        self.ccy_input.setPlaceholderText('USD, EUR, GBP, etc.')
        self.ccy_input.setStyleSheet("border: 2px solid #e9ecef; border-radius: 6px; padding: 10px; font-size: 14px;")
        fx_row.addWidget(self.ccy_input)
        
        fx_btn = QPushButton('💱 Convert')
        fx_btn.setStyleSheet("""
            QPushButton {
                background-color: #4169E1;
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: 600;
                font-size: 14px;
                padding: 12px 20px;
                min-height: 20px;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
            QPushButton:pressed {
                background-color: #004085;
            }
        """)
        fx_btn.clicked.connect(self._on_convert)
        fx_row.addWidget(fx_btn)
        
        self.fx_result = QLabel('')
        self.fx_result.setStyleSheet("""
            color: #2E8B57; 
            font-weight: 700; 
            font-size: 16px;
            padding: 10px; 
            background-color: #f8fff8;
            border: 2px solid #e8f5e8;
            border-radius: 6px;
        """)
        fx_row.addWidget(self.fx_result)
        layout.addLayout(fx_row)

        self.setLayout(layout)
        self.timer = QTimer(self)
        self.timer.setInterval(5000)
        self.timer.timeout.connect(self.refresh)
        self.timer.start()
        self.refresh()

    def refresh(self) -> None:
        self.balance_label.setText(f'Account Balance: GHS {self.account.balance:,.2f}')
        self.tx_list.clear()
        for tx in self.account.transaction_history[-20:]:
            self.tx_list.addItem(f"{tx['timestamp']} - {tx['type']} GHS {tx['amount']:.2f} -> GHS {tx['balance_after']:.2f}")

    def _on_convert(self) -> None:
        ccy = (self.ccy_input.text() or 'USD').upper()
        try:
            amount = convert(self.account.balance, 'GHS', ccy)
            self.fx_result.setText(f"= {amount:.2f} {ccy}")
        except Exception as exc:  # noqa: BLE001
            QMessageBox.critical(self, 'FX Error', str(exc))
