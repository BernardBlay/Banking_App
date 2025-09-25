from __future__ import annotations
from datetime import datetime
from typing import Dict, Any, List
from enum import Enum


class TransferType(Enum):
    INTERNAL = "INTERNAL"  # Between own accounts
    EXTERNAL = "EXTERNAL"  # To other bank accounts
    BILL_PAY = "BILL_PAY"  # Bill payment
    WIRE = "WIRE"         # Wire transfer


class TransferStatus(Enum):
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"


class Transfer:
    def __init__(self, transfer_id: str, from_account: str, to_account: str,
                 amount: float, transfer_type: TransferType, description: str = ""):
        self._transfer_id = transfer_id
        self._from_account = from_account
        self._to_account = to_account
        self._amount = amount
        self._transfer_type = transfer_type
        self._description = description
        self._status = TransferStatus.PENDING
        self._created_date = datetime.utcnow()
        self._processed_date = None
        self._fee = self._calculate_fee()

    @property
    def transfer_id(self) -> str:
        return self._transfer_id

    @property
    def from_account(self) -> str:
        return self._from_account

    @property
    def to_account(self) -> str:
        return self._to_account

    @property
    def amount(self) -> float:
        return self._amount

    @property
    def transfer_type(self) -> TransferType:
        return self._transfer_type

    @property
    def description(self) -> str:
        return self._description

    @property
    def status(self) -> TransferStatus:
        return self._status

    @property
    def fee(self) -> float:
        return self._fee

    def _calculate_fee(self) -> float:
        if self._transfer_type == TransferType.INTERNAL:
            return 0.0
        elif self._transfer_type == TransferType.EXTERNAL:
            return 2.50
        elif self._transfer_type == TransferType.BILL_PAY:
            return 1.00
        elif self._transfer_type == TransferType.WIRE:
            return 25.00
        return 0.0

    def process(self) -> None:
        if self._status == TransferStatus.PENDING:
            self._status = TransferStatus.PROCESSING
            self._processed_date = datetime.utcnow()

    def complete(self) -> None:
        if self._status == TransferStatus.PROCESSING:
            self._status = TransferStatus.COMPLETED

    def fail(self, reason: str = "") -> None:
        if self._status in [TransferStatus.PENDING, TransferStatus.PROCESSING]:
            self._status = TransferStatus.FAILED
            self._description += f" - Failed: {reason}"

    def cancel(self) -> None:
        if self._status == TransferStatus.PENDING:
            self._status = TransferStatus.CANCELLED

    def to_dict(self) -> Dict[str, Any]:
        return {
            'transfer_id': self._transfer_id,
            'from_account': self._from_account,
            'to_account': self._to_account,
            'amount': self._amount,
            'transfer_type': self._transfer_type.value,
            'description': self._description,
            'status': self._status.value,
            'fee': self._fee,
            'created_date': self._created_date.isoformat(),
            'processed_date': self._processed_date.isoformat() if self._processed_date else None
        }


class BillPayee:
    def __init__(self, payee_id: str, name: str, account_number: str, 
                 payee_type: str = "UTILITY"):
        self._payee_id = payee_id
        self._name = name
        self._account_number = account_number
        self._payee_type = payee_type

    @property
    def payee_id(self) -> str:
        return self._payee_id

    @property
    def name(self) -> str:
        return self._name

    @property
    def account_number(self) -> str:
        return self._account_number

    @property
    def payee_type(self) -> str:
        return self._payee_type


class TransferManager:
    def __init__(self):
        self._transfers: Dict[str, Transfer] = {}
        self._payees: Dict[str, BillPayee] = {}
        self._setup_default_payees()

    def _setup_default_payees(self) -> None:
        default_payees = [
            ("ELEC001", "Electric Company", "1234567890", "UTILITY"),
            ("WATER001", "Water Department", "0987654321", "UTILITY"),
            ("GAS001", "Gas Company", "1122334455", "UTILITY"),
            ("CABLE001", "Cable TV", "5566778899", "SERVICE"),
            ("PHONE001", "Phone Company", "9988776655", "SERVICE")
        ]
        
        for payee_id, name, account, payee_type in default_payees:
            self._payees[payee_id] = BillPayee(payee_id, name, account, payee_type)

    def create_transfer(self, from_account: str, to_account: str, amount: float,
                       transfer_type: TransferType, description: str = "") -> str:
        transfer_id = f"TXN_{len(self._transfers) + 1:08d}"
        transfer = Transfer(transfer_id, from_account, to_account, amount, transfer_type, description)
        self._transfers[transfer_id] = transfer
        return transfer_id

    def get_transfer(self, transfer_id: str) -> Transfer:
        if transfer_id not in self._transfers:
            raise ValueError("Transfer not found")
        return self._transfers[transfer_id]

    def get_account_transfers(self, account_number: str) -> List[Transfer]:
        return [t for t in self._transfers.values() 
                if t.from_account == account_number or t.to_account == account_number]

    def get_payees(self) -> List[BillPayee]:
        return list(self._payees.values())

    def add_payee(self, name: str, account_number: str, payee_type: str = "OTHER") -> str:
        payee_id = f"PAYEE_{len(self._payees) + 1:06d}"
        self._payees[payee_id] = BillPayee(payee_id, name, account_number, payee_type)
        return payee_id

    def pay_bill(self, from_account: str, payee_id: str, amount: float, 
                 description: str = "") -> str:
        if payee_id not in self._payees:
            raise ValueError("Payee not found")
        
        payee = self._payees[payee_id]
        return self.create_transfer(from_account, payee.account_number, amount,
                                  TransferType.BILL_PAY, f"Bill payment to {payee.name} - {description}")
