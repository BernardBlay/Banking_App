from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                            QLineEdit, QPushButton, QComboBox, QTableWidget, 
                            QTableWidgetItem, QMessageBox, QTabWidget, QTextEdit,
                            QSpinBox, QDoubleSpinBox, QGroupBox, QFormLayout)
from PyQt6.QtCore import Qt
from banking_app.core.loans.loan import LoanManager, LoanType, LoanStatus


class LoanApplicationTab(QWidget):
    def __init__(self, loan_manager: LoanManager):
        super().__init__()
        self.loan_manager = loan_manager
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        # Application form
        form_group = QGroupBox("Loan Application")
        form_layout = QFormLayout()
        
        self.customer_id_input = QLineEdit()
        self.customer_id_input.setText("CUST001")
        form_layout.addRow("Customer ID:", self.customer_id_input)
        
        self.amount_input = QDoubleSpinBox()
        self.amount_input.setRange(1000, 1000000)
        self.amount_input.setValue(25000)
        form_layout.addRow("Loan Amount ($):", self.amount_input)
        
        self.loan_type_combo = QComboBox()
        self.loan_type_combo.addItems(["PERSONAL", "MORTGAGE", "AUTO", "BUSINESS"])
        form_layout.addRow("Loan Type:", self.loan_type_combo)
        
        self.term_input = QSpinBox()
        self.term_input.setRange(12, 360)
        self.term_input.setValue(60)
        form_layout.addRow("Term (months):", self.term_input)
        
        self.credit_score_input = QSpinBox()
        self.credit_score_input.setRange(300, 850)
        self.credit_score_input.setValue(720)
        form_layout.addRow("Credit Score:", self.credit_score_input)
        
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Buttons
        button_layout = QHBoxLayout()
        apply_btn = QPushButton("Apply for Loan")
        apply_btn.clicked.connect(self._apply_for_loan)
        button_layout.addWidget(apply_btn)
        
        layout.addLayout(button_layout)
        self.setLayout(layout)

    def _apply_for_loan(self) -> None:
        try:
            customer_id = self.customer_id_input.text()
            amount = self.amount_input.value()
            loan_type = LoanType(self.loan_type_combo.currentText())
            term_months = self.term_input.value()
            credit_score = self.credit_score_input.value()
            
            loan_id = self.loan_manager.apply_for_loan(
                customer_id, amount, loan_type, term_months, credit_score
            )
            
            QMessageBox.information(
                self, "Application Submitted", 
                f"Loan application submitted successfully!\nLoan ID: {loan_id}"
            )
            
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))


class LoanManagementTab(QWidget):
    def __init__(self, loan_manager: LoanManager):
        super().__init__()
        self.loan_manager = loan_manager
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        # Customer ID input
        customer_layout = QHBoxLayout()
        customer_layout.addWidget(QLabel("Customer ID:"))
        self.customer_id_input = QLineEdit()
        self.customer_id_input.setText("CUST001")
        customer_layout.addWidget(self.customer_id_input)
        
        load_btn = QPushButton("Load Loans")
        load_btn.clicked.connect(self._load_loans)
        customer_layout.addWidget(load_btn)
        
        layout.addLayout(customer_layout)
        
        # Loans table
        self.loans_table = QTableWidget()
        self.loans_table.setColumnCount(7)
        self.loans_table.setHorizontalHeaderLabels([
            "Loan ID", "Type", "Amount", "Rate", "Term", "Status", "Balance"
        ])
        layout.addWidget(self.loans_table)
        
        # Payment section
        payment_group = QGroupBox("Make Payment")
        payment_layout = QFormLayout()
        
        self.payment_loan_id = QLineEdit()
        payment_layout.addRow("Loan ID:", self.payment_loan_id)
        
        self.payment_amount = QDoubleSpinBox()
        self.payment_amount.setRange(1, 100000)
        self.payment_amount.setValue(500)
        payment_layout.addRow("Payment Amount ($):", self.payment_amount)
        
        make_payment_btn = QPushButton("Make Payment")
        make_payment_btn.clicked.connect(self._make_payment)
        payment_layout.addRow(make_payment_btn)
        
        payment_group.setLayout(payment_layout)
        layout.addWidget(payment_group)
        
        self.setLayout(layout)

    def _load_loans(self) -> None:
        try:
            customer_id = self.customer_id_input.text()
            loans = self.loan_manager.get_customer_loans(customer_id)
            
            self.loans_table.setRowCount(len(loans))
            
            for row, loan in enumerate(loans):
                self.loans_table.setItem(row, 0, QTableWidgetItem(loan.loan_id))
                self.loans_table.setItem(row, 1, QTableWidgetItem(loan.loan_type.value))
                self.loans_table.setItem(row, 2, QTableWidgetItem(f"${loan.amount:,.2f}"))
                self.loans_table.setItem(row, 3, QTableWidgetItem(f"{loan.interest_rate:.2%}"))
                self.loans_table.setItem(row, 4, QTableWidgetItem(f"{loan.term_months} months"))
                self.loans_table.setItem(row, 5, QTableWidgetItem(loan.status.value))
                self.loans_table.setItem(row, 6, QTableWidgetItem(f"${loan.remaining_balance:,.2f}"))
                
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def _make_payment(self) -> None:
        try:
            loan_id = self.payment_loan_id.text()
            amount = self.payment_amount.value()
            
            loan = self.loan_manager.get_loan(loan_id)
            payment = loan.make_payment(amount)
            
            QMessageBox.information(
                self, "Payment Successful",
                f"Payment of ${amount:.2f} processed successfully!\n"
                f"Interest: ${payment['interest_payment']:.2f}\n"
                f"Principal: ${payment['principal_payment']:.2f}\n"
                f"Remaining Balance: ${payment['remaining_balance']:.2f}"
            )
            
            self._load_loans()  # Refresh the table
            
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))


class LoanCalculatorTab(QWidget):
    def __init__(self):
        super().__init__()
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        # Calculator form
        calc_group = QGroupBox("Loan Calculator")
        calc_layout = QFormLayout()
        
        self.calc_amount = QDoubleSpinBox()
        self.calc_amount.setRange(1000, 10000000)
        self.calc_amount.setValue(250000)
        calc_layout.addRow("Loan Amount ($):", self.calc_amount)
        
        self.calc_rate = QDoubleSpinBox()
        self.calc_rate.setRange(0.01, 0.30)
        self.calc_rate.setSingleStep(0.01)
        self.calc_rate.setValue(0.05)
        self.calc_rate.setSuffix("%")
        calc_layout.addRow("Interest Rate (%):", self.calc_rate)
        
        self.calc_term = QSpinBox()
        self.calc_term.setRange(12, 480)
        self.calc_term.setValue(360)
        calc_layout.addRow("Term (months):", self.calc_term)
        
        calc_btn = QPushButton("Calculate")
        calc_btn.clicked.connect(self._calculate)
        calc_layout.addRow(calc_btn)
        
        calc_group.setLayout(calc_layout)
        layout.addWidget(calc_group)
        
        # Results
        self.results_text = QTextEdit()
        self.results_text.setReadOnly(True)
        layout.addWidget(self.results_text)
        
        self.setLayout(layout)

    def _calculate(self) -> None:
        try:
            amount = self.calc_amount.value()
            rate = self.calc_rate.value() / 100
            term = self.calc_term.value()
            
            if rate == 0:
                monthly_payment = amount / term
            else:
                monthly_rate = rate / 12
                monthly_payment = amount * (monthly_rate * (1 + monthly_rate) ** term) / \
                               ((1 + monthly_rate) ** term - 1)
            
            total_payment = monthly_payment * term
            total_interest = total_payment - amount
            
            results = f"""Loan Calculation Results:
            
Loan Amount: ${amount:,.2f}
Interest Rate: {rate:.2%}
Term: {term} months

Monthly Payment: ${monthly_payment:,.2f}
Total Payment: ${total_payment:,.2f}
Total Interest: ${total_interest:,.2f}

Payment Schedule (First 12 months):
Month | Payment | Interest | Principal | Balance
------|---------|----------|-----------|--------"""
            
            balance = amount
            for month in range(1, min(13, term + 1)):
                interest_payment = balance * (rate / 12)
                principal_payment = monthly_payment - interest_payment
                balance -= principal_payment
                
                results += f"\n{month:5d} | ${monthly_payment:7,.2f} | ${interest_payment:8,.2f} | ${principal_payment:9,.2f} | ${balance:7,.2f}"
            
            self.results_text.setText(results)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))


class LoansTab(QWidget):
    def __init__(self):
        super().__init__()
        self.loan_manager = LoanManager()
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()
        
        tabs = QTabWidget()
        tabs.addTab(LoanApplicationTab(self.loan_manager), "Apply for Loan")
        tabs.addTab(LoanManagementTab(self.loan_manager), "Manage Loans")
        tabs.addTab(LoanCalculatorTab(), "Loan Calculator")
        
        layout.addWidget(tabs)
        self.setLayout(layout)
