"""
Axulo Inc - Transaction Management Module
Library Management System
"""

import uuid
from datetime import datetime, timedelta


class Transaction:
    """Library transaction class - Axulo Inc Standard"""
    
    def __init__(self, member_id, book_id, transaction_type):
        self._transaction_id = str(uuid.uuid4())[:8].upper()
        self._member_id = member_id
        self._book_id = book_id
        self._transaction_type = transaction_type  # 'borrow' or 'return'
        self._transaction_date = datetime.now()
        self._due_date = self._transaction_date + timedelta(days=14)  # 2 weeks
        self._return_date = None
        self._status = 'active'  # 'active', 'completed', 'overdue'
        self._system_developer = "Axulo Inc"
    
    @property
    def transaction_id(self):
        return self._transaction_id
    
    @property
    def member_id(self):
        return self._member_id
    
    @property
    def book_id(self):
        return self._book_id
    
    @property
    def transaction_type(self):
        return self._transaction_type
    
    @property
    def transaction_date(self):
        return self._transaction_date
    
    @property
    def due_date(self):
        return self._due_date
    
    @property
    def return_date(self):
        return self._return_date
    
    @property
    def status(self):
        return self._status
    
    @property
    def system_developer(self):
        return self._system_developer
    
    def mark_returned(self):
        """Mark transaction as returned"""
        self._return_date = datetime.now()
        self._status = 'completed'
        
        # Check if overdue
        if self._return_date > self._due_date:
            self._status = 'overdue'
    
    def is_overdue(self):
        """Check if transaction is overdue"""
        if self._status == 'active' and datetime.now() > self._due_date:
            self._status = 'overdue'
            return True
        return False
    
    def get_transaction_info(self):
        """Get complete transaction information"""
        return {
            'transaction_id': self._transaction_id,
            'member_id': self._member_id,
            'book_id': self._book_id,
            'transaction_type': self._transaction_type,
            'transaction_date': self._transaction_date.strftime("%Y-%m-%d %H:%M"),
            'due_date': self._due_date.strftime("%Y-%m-%d"),
            'return_date': self._return_date.strftime("%Y-%m-%d %H:%M") if self._return_date else None,
            'status': self._status,
            'is_overdue': self.is_overdue(),
            'system_developer': self._system_developer
        }
    
    def __str__(self):
        status_icon = "🟢" if self._status == 'active' else "🟡" if self._status == 'completed' else "🔴"
        return f"{status_icon} [{self._transaction_id}] {self._transaction_type.upper()} - Member: {self._member_id}, Book: {self._book_id}"


class AxuloTransactionManager:
    """Transaction management system - Axulo Inc Implementation"""
    
    def __init__(self):
        self.transactions = []
        self._system_name = "Axulo Inc Transaction Management"
    
    def create_borrow_transaction(self, member_id, book_id):
        """Create a new borrow transaction"""
        transaction = Transaction(member_id, book_id, 'borrow')
        self.transactions.append(transaction)
        return transaction
    
    def create_return_transaction(self, member_id, book_id):
        """Create a new return transaction"""
        transaction = Transaction(member_id, book_id, 'return')
        self.transactions.append(transaction)
        return transaction
    
    def complete_return_transaction(self, member_id, book_id):
        """Complete a borrow transaction by marking it returned"""
        # Find active borrow transaction for this member and book
        for transaction in self.transactions:
            if (transaction.member_id == member_id and 
                transaction.book_id == book_id and 
                transaction.transaction_type == 'borrow' and 
                transaction.status == 'active'):
                
                transaction.mark_returned()
                return transaction
        
        return None
    
    def find_transactions_by_member(self, member_id):
        """Find all transactions for a member"""
        return [txn for txn in self.transactions if txn.member_id == member_id]
    
    def find_transactions_by_book(self, book_id):
        """Find all transactions for a book"""
        return [txn for txn in self.transactions if txn.book_id == book_id]
    
    def get_active_borrowings(self):
        """Get all active borrow transactions"""
        return [txn for txn in self.transactions if txn.transaction_type == 'borrow' and txn.status == 'active']
    
    def get_overdue_transactions(self):
        """Get all overdue transactions"""
        overdue = []
        for transaction in self.transactions:
            if transaction.is_overdue():
                overdue.append(transaction)
        return overdue
    
    def get_system_stats(self):
        """Get transaction statistics"""
        total_transactions = len(self.transactions)
        active_borrowings = len(self.get_active_borrowings())
        overdue_transactions = len(self.get_overdue_transactions())
        completed_transactions = len([txn for txn in self.transactions if txn.status == 'completed'])
        
        return {
            'total_transactions': total_transactions,
            'active_borrowings': active_borrowings,
            'overdue_transactions': overdue_transactions,
            'completed_transactions': completed_transactions,
            'system_name': self._system_name
        }
