from __future__ import annotations
from abc import ABC, abstractmethod
from datetime import datetime, timedelta
from typing import Dict, Any, List
from enum import Enum


class LoanStatus(Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    ACTIVE = "ACTIVE"
    PAID_OFF = "PAID_OFF"
    DEFAULTED = "DEFAULTED"


class LoanType(Enum):
    PERSONAL = "PERSONAL"
    MORTGAGE = "MORTGAGE"
    AUTO = "AUTO"
    BUSINESS = "BUSINESS"


class Loan(ABC):
    def __init__(self, loan_id: str, customer_id: str, amount: float, 
                 interest_rate: float, term_months: int, loan_type: LoanType):
        self._loan_id = loan_id
        self._customer_id = customer_id
        self._amount = amount
        self._interest_rate = interest_rate
        self._term_months = term_months
        self._loan_type = loan_type
        self._status = LoanStatus.PENDING
        self._application_date = datetime.utcnow()
        self._approval_date = None
        self._payments: List[Dict[str, Any]] = []
        self._remaining_balance = amount

    @property
    def loan_id(self) -> str:
        return self._loan_id

    @property
    def customer_id(self) -> str:
        return self._customer_id

    @property
    def amount(self) -> float:
        return self._amount

    @property
    def interest_rate(self) -> float:
        return self._interest_rate

    @property
    def term_months(self) -> int:
        return self._term_months

    @property
    def loan_type(self) -> LoanType:
        return self._loan_type

    @property
    def status(self) -> LoanStatus:
        return self._status

    @property
    def remaining_balance(self) -> float:
        return self._remaining_balance

    def approve(self) -> None:
        if self._status == LoanStatus.PENDING:
            self._status = LoanStatus.APPROVED
            self._approval_date = datetime.utcnow()

    def reject(self) -> None:
        if self._status == LoanStatus.PENDING:
            self._status = LoanStatus.REJECTED

    def activate(self) -> None:
        if self._status == LoanStatus.APPROVED:
            self._status = LoanStatus.ACTIVE

    def make_payment(self, amount: float) -> Dict[str, Any]:
        if self._status != LoanStatus.ACTIVE:
            raise ValueError("Loan is not active")
        
        if amount <= 0:
            raise ValueError("Payment amount must be positive")
        
        interest_payment = self._calculate_interest_payment()
        principal_payment = min(amount - interest_payment, self._remaining_balance)
        
        if amount < interest_payment:
            raise ValueError("Payment must cover at least the interest")
        
        self._remaining_balance -= principal_payment
        
        payment = {
            'date': datetime.utcnow().isoformat(),
            'amount': amount,
            'interest_payment': interest_payment,
            'principal_payment': principal_payment,
            'remaining_balance': self._remaining_balance
        }
        
        self._payments.append(payment)
        
        if self._remaining_balance <= 0:
            self._status = LoanStatus.PAID_OFF
        
        return payment

    def _calculate_interest_payment(self) -> float:
        return self._remaining_balance * (self._interest_rate / 12)

    @abstractmethod
    def calculate_monthly_payment(self) -> float:
        raise NotImplementedError

    def get_payment_schedule(self) -> List[Dict[str, Any]]:
        monthly_payment = self.calculate_monthly_payment()
        schedule = []
        balance = self._amount
        
        for month in range(1, self._term_months + 1):
            interest_payment = balance * (self._interest_rate / 12)
            principal_payment = monthly_payment - interest_payment
            balance -= principal_payment
            
            schedule.append({
                'month': month,
                'payment': monthly_payment,
                'interest': interest_payment,
                'principal': principal_payment,
                'balance': max(0, balance)
            })
        
        return schedule


class PersonalLoan(Loan):
    def __init__(self, loan_id: str, customer_id: str, amount: float, 
                 interest_rate: float, term_months: int):
        super().__init__(loan_id, customer_id, amount, interest_rate, term_months, LoanType.PERSONAL)

    def calculate_monthly_payment(self) -> float:
        if self._interest_rate == 0:
            return self._amount / self._term_months
        
        monthly_rate = self._interest_rate / 12
        return self._amount * (monthly_rate * (1 + monthly_rate) ** self._term_months) / \
               ((1 + monthly_rate) ** self._term_months - 1)


class MortgageLoan(Loan):
    def __init__(self, loan_id: str, customer_id: str, amount: float, 
                 interest_rate: float, term_months: int):
        super().__init__(loan_id, customer_id, amount, interest_rate, term_months, LoanType.MORTGAGE)

    def calculate_monthly_payment(self) -> float:
        monthly_rate = self._interest_rate / 12
        return self._amount * (monthly_rate * (1 + monthly_rate) ** self._term_months) / \
               ((1 + monthly_rate) ** self._term_months - 1)


class LoanManager:
    def __init__(self):
        self._loans: Dict[str, Loan] = {}
        self._applications: List[Dict[str, Any]] = []

    def apply_for_loan(self, customer_id: str, amount: float, 
                      loan_type: LoanType, term_months: int, 
                      credit_score: int) -> str:
        # Simple credit assessment
        if credit_score < 600:
            interest_rate = 0.15
        elif credit_score < 700:
            interest_rate = 0.12
        elif credit_score < 750:
            interest_rate = 0.08
        else:
            interest_rate = 0.05
        
        loan_id = f"LOAN_{len(self._loans) + 1:06d}"
        
        if loan_type == LoanType.PERSONAL:
            loan = PersonalLoan(loan_id, customer_id, amount, interest_rate, term_months)
        elif loan_type == LoanType.MORTGAGE:
            loan = MortgageLoan(loan_id, customer_id, amount, interest_rate, term_months)
        else:
            raise ValueError(f"Unsupported loan type: {loan_type}")
        
        self._loans[loan_id] = loan
        
        application = {
            'loan_id': loan_id,
            'customer_id': customer_id,
            'amount': amount,
            'loan_type': loan_type.value,
            'term_months': term_months,
            'interest_rate': interest_rate,
            'credit_score': credit_score,
            'application_date': loan._application_date.isoformat(),
            'status': loan.status.value
        }
        
        self._applications.append(application)
        return loan_id

    def get_loan(self, loan_id: str) -> Loan:
        if loan_id not in self._loans:
            raise ValueError("Loan not found")
        return self._loans[loan_id]

    def get_customer_loans(self, customer_id: str) -> List[Loan]:
        return [loan for loan in self._loans.values() if loan.customer_id == customer_id]

    def approve_loan(self, loan_id: str) -> None:
        loan = self.get_loan(loan_id)
        loan.approve()

    def reject_loan(self, loan_id: str) -> None:
        loan = self.get_loan(loan_id)
        loan.reject()

    def get_pending_applications(self) -> List[Dict[str, Any]]:
        return [app for app in self._applications if app['status'] == 'PENDING']
