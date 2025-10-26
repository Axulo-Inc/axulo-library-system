Axulo Inc - Transaction Management Module
Library Management System
"""

import uuid
from datetime import datetime


class Transaction:
    """Library transaction class - Axulo Inc Standard"""
    
    def __init__(self, member_id, book_id, transaction_type):
        self._transaction_id = str(uuid.uuid4())[:8].upper()
        self._member_id = member_id
        self._book_id = book_id
        self._transaction_type = transaction_type  # 'borrow' or 'return'
        self._transaction_date = datetime.now()
        self._system_developer = "Axulo Inc"
    
    # Property getters for encapsulation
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
    def system_developer(self):
        return self._system_developer
    
    def get_transaction_info(self):
        """Get complete transaction information"""
        return {
            'transaction_id': self._transaction_id,
            'member_id': self._member_id,
            'book_id': self._book_id,
            'transaction_type': self._transaction_type,
            'transaction_date': self._transaction_date.strftime("%Y-%m-%d %H:%M:%S"),
            'system_developer': self._system_developer
        }
    
    def __str__(self):
        action = "borrowed" if self._transaction_type == "borrow" else "returned"
        return f"[{self._transaction_id}] Member {self._member_id} {action} book {self._book_id}"


class AxuloTransactionManager:
    """Transaction management system - Axulo Inc Implementation"""
    
    def __init__(self):
        self.transactions = []
        self._system_name = "Axulo Inc Transaction Management"
    
    def create_transaction(self, member_id, book_id, transaction_type):
        """Create a new transaction"""
        if transaction_type not in ['borrow', 'return']:
            raise ValueError("Transaction type must be 'borrow' or 'return'")
        
        transaction = Transaction(member_id, book_id, transaction_type)
        self.transactions.append(transaction)
        return transaction
    
    def find_transactions_by_member(self, member_id):
        """Find all transactions for a member"""
        return [t for t in self.transactions if t.member_id == member_id]
    
    def find_transactions_by_book(self, book_id):
        """Find all transactions for a book"""
        return [t for t in self.transactions if t.book_id == book_id]
    
    def get_recent_transactions(self, limit=10):
        """Get recent transactions"""
        sorted_transactions = sorted(self.transactions, 
                                   key=lambda x: x.transaction_date, 
                                   reverse=True)
        return sorted_transactions[:limit]
    
    def get_borrow_transactions(self):
        """Get all borrow transactions"""
        return [t for t in self.transactions if t.transaction_type == 'borrow']
    
    def get_return_transactions(self):
        """Get all return transactions"""
        return [t for t in self.transactions if t.transaction_type == 'return']
    
    def get_system_stats(self):
        """Get transaction statistics"""
        total_transactions = len(self.transactions)
        borrow_transactions = len(self.get_borrow_transactions())
        return_transactions = len(self.get_return_transactions())
        
        return {
            'total_transactions': total_transactions,
            'borrow_transactions': borrow_transactions,
            'return_transactions': return_transactions,
            'system_name': self._system_name
        }
