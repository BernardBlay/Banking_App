from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                            QLineEdit, QPushButton, QComboBox, QTableWidget, 
                            QTableWidgetItem, QMessageBox, QTabWidget, QTextEdit,
                            QDoubleSpinBox, QGroupBox, QFormLayout, QListWidget)
from PyQt6.QtCore import Qt
from banking_app.core.transfers.transfer import TransferManager, TransferType


class InternalTransferTab(QWidget):
    def __init__(self, transfer_manager: TransferManager):
        super().__init__()
        self.transfer_manager = transfer_manager
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        # Transfer form
        form_group = QGroupBox("Internal Transfer")
        form_layout = QFormLayout()
        
        self.from_account_input = QLineEdit()
        self.from_account_input.setText("ATM001")
        form_layout.addRow("From Account:", self.from_account_input)
        
        self.to_account_input = QLineEdit()
        self.to_account_input.setText("WEB001")
        form_layout.addRow("To Account:", self.to_account_input)
        
        self.amount_input = QDoubleSpinBox()
        self.amount_input.setRange(0.01, 100000)
        self.amount_input.setValue(100)
        form_layout.addRow("Amount ($):", self.amount_input)
        
        self.description_input = QLineEdit()
        self.description_input.setPlaceholderText("Transfer description")
        form_layout.addRow("Description:", self.description_input)
        
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Transfer button
        transfer_btn = QPushButton("Transfer")
        transfer_btn.clicked.connect(self._make_transfer)
        layout.addWidget(transfer_btn)
        
        self.setLayout(layout)

    def _make_transfer(self) -> None:
        try:
            from_account = self.from_account_input.text()
            to_account = self.to_account_input.text()
            amount = self.amount_input.value()
            description = self.description_input.text()
            
            transfer_id = self.transfer_manager.create_transfer(
                from_account, to_account, amount, TransferType.INTERNAL, description
            )
            
            QMessageBox.information(
                self, "Transfer Initiated",
                f"Transfer initiated successfully!\nTransfer ID: {transfer_id}\nAmount: ${amount:.2f}"
            )
            
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))


class BillPayTab(QWidget):
    def __init__(self, transfer_manager: TransferManager):
        super().__init__()
        self.transfer_manager = transfer_manager
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        # Payee selection
        payee_group = QGroupBox("Select Payee")
        payee_layout = QVBoxLayout()
        
        self.payee_list = QListWidget()
        self._load_payees()
        payee_layout.addWidget(self.payee_list)
        
        payee_group.setLayout(payee_layout)
        layout.addWidget(payee_group)
        
        # Payment form
        payment_group = QGroupBox("Payment Details")
        payment_layout = QFormLayout()
        
        self.from_account_input = QLineEdit()
        self.from_account_input.setText("ATM001")
        payment_layout.addRow("From Account:", self.from_account_input)
        
        self.amount_input = QDoubleSpinBox()
        self.amount_input.setRange(0.01, 10000)
        self.amount_input.setValue(50)
        payment_layout.addRow("Amount ($):", self.amount_input)
        
        self.description_input = QLineEdit()
        self.description_input.setPlaceholderText("Payment description")
        payment_layout.addRow("Description:", self.description_input)
        
        payment_group.setLayout(payment_layout)
        layout.addWidget(payment_group)
        
        # Payment button
        pay_btn = QPushButton("Pay Bill")
        pay_btn.clicked.connect(self._pay_bill)
        layout.addWidget(pay_btn)
        
        # Add new payee section
        add_payee_group = QGroupBox("Add New Payee")
        add_payee_layout = QFormLayout()
        
        self.new_payee_name = QLineEdit()
        add_payee_layout.addRow("Payee Name:", self.new_payee_name)
        
        self.new_payee_account = QLineEdit()
        add_payee_layout.addRow("Account Number:", self.new_payee_account)
        
        self.new_payee_type = QComboBox()
        self.new_payee_type.addItems(["UTILITY", "SERVICE", "CREDIT_CARD", "OTHER"])
        add_payee_layout.addRow("Type:", self.new_payee_type)
        
        add_payee_btn = QPushButton("Add Payee")
        add_payee_btn.clicked.connect(self._add_payee)
        add_payee_layout.addRow(add_payee_btn)
        
        add_payee_group.setLayout(add_payee_layout)
        layout.addWidget(add_payee_group)
        
        self.setLayout(layout)

    def _load_payees(self) -> None:
        self.payee_list.clear()
        payees = self.transfer_manager.get_payees()
        for payee in payees:
            self.payee_list.addItem(f"{payee.name} ({payee.payee_type}) - {payee.account_number}")

    def _pay_bill(self) -> None:
        try:
            current_item = self.payee_list.currentItem()
            if not current_item:
                QMessageBox.warning(self, "Warning", "Please select a payee")
                return
            
            # Extract payee ID from the item text (simplified)
            payee_text = current_item.text()
            payee_id = payee_text.split(" - ")[1]  # This is a simplified approach
            
            from_account = self.from_account_input.text()
            amount = self.amount_input.value()
            description = self.description_input.text()
            
            transfer_id = self.transfer_manager.pay_bill(from_account, payee_id, amount, description)
            
            QMessageBox.information(
                self, "Bill Payment Initiated",
                f"Bill payment initiated successfully!\nTransfer ID: {transfer_id}\nAmount: ${amount:.2f}"
            )
            
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def _add_payee(self) -> None:
        try:
            name = self.new_payee_name.text()
            account = self.new_payee_account.text()
            payee_type = self.new_payee_type.currentText()
            
            if not name or not account:
                QMessageBox.warning(self, "Warning", "Please fill in all fields")
                return
            
            payee_id = self.transfer_manager.add_payee(name, account, payee_type)
            
            QMessageBox.information(
                self, "Payee Added",
                f"Payee added successfully!\nPayee ID: {payee_id}"
            )
            
            self._load_payees()  # Refresh the list
            self.new_payee_name.clear()
            self.new_payee_account.clear()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))


class TransferHistoryTab(QWidget):
    def __init__(self, transfer_manager: TransferManager):
        super().__init__()
        self.transfer_manager = transfer_manager
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        # Account selection
        account_layout = QHBoxLayout()
        account_layout.addWidget(QLabel("Account Number:"))
        self.account_input = QLineEdit()
        self.account_input.setText("ATM001")
        account_layout.addWidget(self.account_input)
        
        load_btn = QPushButton("Load History")
        load_btn.clicked.connect(self._load_history)
        account_layout.addWidget(load_btn)
        
        layout.addLayout(account_layout)
        
        # Transfer history table
        self.history_table = QTableWidget()
        self.history_table.setColumnCount(8)
        self.history_table.setHorizontalHeaderLabels([
            "Transfer ID", "From", "To", "Amount", "Type", "Status", "Fee", "Date"
        ])
        layout.addWidget(self.history_table)
        
        self.setLayout(layout)

    def _load_history(self) -> None:
        try:
            account_number = self.account_input.text()
            transfers = self.transfer_manager.get_account_transfers(account_number)
            
            self.history_table.setRowCount(len(transfers))
            
            for row, transfer in enumerate(transfers):
                self.history_table.setItem(row, 0, QTableWidgetItem(transfer.transfer_id))
                self.history_table.setItem(row, 1, QTableWidgetItem(transfer.from_account))
                self.history_table.setItem(row, 2, QTableWidgetItem(transfer.to_account))
                self.history_table.setItem(row, 3, QTableWidgetItem(f"${transfer.amount:.2f}"))
                self.history_table.setItem(row, 4, QTableWidgetItem(transfer.transfer_type.value))
                self.history_table.setItem(row, 5, QTableWidgetItem(transfer.status.value))
                self.history_table.setItem(row, 6, QTableWidgetItem(f"${transfer.fee:.2f}"))
                self.history_table.setItem(row, 7, QTableWidgetItem(transfer._created_date.strftime("%Y-%m-%d %H:%M")))
                
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))


class TransfersTab(QWidget):
    def __init__(self):
        super().__init__()
        self.transfer_manager = TransferManager()
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        tabs = QTabWidget()
        tabs.addTab(InternalTransferTab(self.transfer_manager), "Internal Transfer")
        tabs.addTab(BillPayTab(self.transfer_manager), "Bill Pay")
        tabs.addTab(TransferHistoryTab(self.transfer_manager), "Transfer History")
        
        layout.addWidget(tabs)
        self.setLayout(layout)
