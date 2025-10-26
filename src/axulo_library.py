"""
Axulo Inc - Main Library Management System
Core integration module
"""

from .axulo_brand import AxuloBrand
from .book import AxuloBookManager
from .member import AxuloMemberManager
from .transaction import AxuloTransactionManager
from .database import AxuloDatabase
from datetime import datetime
import json


class AxuloLibrarySystem:
    """Main library management system - Axulo Inc Implementation"""
    
    def __init__(self, db_path="axulo_library.db"):
        self.brand = AxuloBrand()
        self.book_manager = AxuloBookManager()
        self.member_manager = AxuloMemberManager()
        self.transaction_manager = AxuloTransactionManager()
        self.database = AxuloDatabase(db_path)
        self._initialize_system()
    
    def _initialize_system(self):
        """Initialize the library system"""
        print(self.brand.get_header())
        print("Initializing Axulo Digital Library System...")
        
        # Load existing data from database
        try:
            self.database.initialize_tables()
            self._load_data()
            print("✓ System initialized successfully")
        except Exception as e:
            print(f"✗ System initialization failed: {e}")
    
    def _load_data(self):
        """Load data from database"""
        # Load books
        books_data = self.database.get_all_books()
        for book_data in books_data:
            self.book_manager.add_book(
                title=book_data['title'],
                author=book_data['author'],
                isbn=book_data['isbn'],
                genre=book_data['genre'],
                publication_year=book_data['publication_year']
            )
        
        # Load members
        members_data = self.database.get_all_members()
        for member_data in members_data:
            self.member_manager.add_member(
                name=member_data['name'],
                email=member_data['email'],
                address=member_data['address']
            )
    
    def borrow_book(self, member_id, book_id):
        """Borrow a book - Axulo Inc Process"""
        member = self.member_manager.find_member_by_id(member_id)
        book = self.book_manager.find_book_by_id(book_id)
        
        if not member:
            return {'success': False, 'message': 'Member not found'}
        
        if not book:
            return {'success': False, 'message': 'Book not found'}
        
        if not book.is_available:
            return {'success': False, 'message': 'Book not available'}
        
        # Create transaction
        transaction = self.transaction_manager.create_borrow_transaction(
            member_id=member_id,
            book_id=book_id
        )
        
        # Update book status
        book.borrow()
        
        # Update member's borrowed books
        member.borrow_book(book_id)
        
        # Save to database
        self.database.save_transaction(transaction)
        self.database.update_book_status(book_id, False)
        
        return {
            'success': True,
            'message': f'Book "{book.title}" borrowed successfully',
            'transaction_id': transaction.transaction_id,
            'due_date': transaction.due_date
        }
    
    def return_book(self, member_id, book_id):
        """Return a book - Axulo Inc Process"""
        member = self.member_manager.find_member_by_id(member_id)
        book = self.book_manager.find_book_by_id(book_id)
        
        if not member or not book:
            return {'success': False, 'message': 'Member or book not found'}
        
        # Complete transaction
        transaction = self.transaction_manager.complete_return_transaction(
            member_id=member_id,
            book_id=book_id
        )
        
        if not transaction:
            return {'success': False, 'message': 'No active borrowing transaction found'}
        
        # Update book status
        book.return_book()
        
        # Update member's borrowed books
        member.return_book(book_id)
        
        # Save to database
        self.database.update_transaction(transaction.transaction_id, {
            'return_date': datetime.now().isoformat(),
            'status': 'returned'
        })
        self.database.update_book_status(book_id, True)
        
        return {
            'success': True,
            'message': f'Book "{book.title}" returned successfully',
            'transaction_id': transaction.transaction_id
        }
    
    def get_system_overview(self):
        """Get comprehensive system overview"""
        book_stats = self.book_manager.get_system_stats()
        member_stats = self.member_manager.get_system_stats()
        transaction_stats = self.transaction_manager.get_system_stats()
        
        return {
            'brand': self.brand.get_brand_info(),
            'books': book_stats,
            'members': member_stats,
            'transactions': transaction_stats,
            'timestamp': datetime.now().isoformat()
        }
    
    def search_books(self, query):
        """Search books by title, author, or genre"""
        return self.book_manager.search_books(query)
    
    def search_members(self, query):
        """Search members by name or email"""
        return self.member_manager.find_members_by_name(query)
    
    def add_new_book(self, title, author, isbn, genre, publication_year):
        """Add a new book to the library"""
        book = self.book_manager.add_book(title, author, isbn, genre, publication_year)
        if book:
            self.database.save_book(book)
        return book
    
    def register_new_member(self, name, email, address):
        """Register a new library member"""
        member = self.member_manager.add_member(name, email, address)
        if member:
            self.database.save_member(member)
        return member
    
    def export_data(self, format='json'):
        """Export library data"""
        data = {
            'system_info': self.brand.get_brand_info(),
            'books': [book.get_book_info() for book in self.book_manager.books],
            'members': [member.get_member_info() for member in self.member_manager.members],
            'transactions': [txn.get_transaction_info() for txn in self.transaction_manager.transactions],
            'export_date': datetime.now().isoformat()
        }
        
        if format == 'json':
            return json.dumps(data, indent=2)
        else:
            return data
    
    def __str__(self):
        overview = self.get_system_overview()
        return f"""
{AxuloBrand.get_header()}
System Overview:
- Books: {overview['books']['total_books']} total, {overview['books']['available_books']} available
- Members: {overview['members']['total_members']} total, {overview['members']['active_members']} active
- Transactions: {overview['transactions']['total_transactions']} total
- Developed by: {self.brand.DEVELOPER}
"""
