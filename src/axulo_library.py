"""
Axulo Inc - Main Library Management System
Core system implementation
"""

from .axulo_brand import AxuloCompany, AxuloProject
from .book import AxuloBookManager, Book
from .member import AxuloMemberManager, Member
from .transaction import AxuloTransactionManager, Transaction
from datetime import datetime


class AxuloDigitalLibrary:
    """
    Axulo Digital Library Management System
    Developed by Axulo Inc - Innovating Digital Solutions
    """
    
    def __init__(self, library_name="Axulo Digital Library"):
        self.company = AxuloCompany()
        self.project = AxuloProject()
        self.library_name = library_name
        
        # Initialize managers
        self.book_manager = AxuloBookManager()
        self.member_manager = AxuloMemberManager()
        self.transaction_manager = AxuloTransactionManager()
        
        # System metadata
        self._system_version = "1.0.0"
        self._established_date = datetime.now()
    
    def get_system_info(self):
        """Get complete system information"""
        return {
            'system_name': self.library_name,
            'developed_by': self.company.name,
            'company_slogan': self.company.slogan,
            'system_version': self._system_version,
            'established_date': self._established_date.strftime("%Y-%m-%d"),
            'total_books': len(self.book_manager.books),
            'total_members': len(self.member_manager.members),
            'total_transactions': len(self.transaction_manager.transactions)
        }
    
    def display_system_banner(self):
        """Display Axulo Inc system banner"""
        banner = f"""
        ╔═══════════════════════════════════════════════════╗
        ║                  AXULO INC                        ║
        ║           Digital Library System                  ║
        ║                                                   ║
        ║  🏢 {self.company.name:^40}  ║
        ║  💡 {self.company.slogan:^40}  ║
        ║  📚 {self.library_name:^40}  ║
        ║  🚀 Version {self._system_version:^30}  ║
        ╚═══════════════════════════════════════════════════╝
        """
        print(banner)
    
    def add_sample_data(self):
        """Add sample data for demonstration"""
        # Add sample books
        sample_books = [
            ("The Great Gatsby", "F. Scott Fitzgerald", "978-0-7432-7356-5", 1925, "Fiction"),
            ("To Kill a Mockingbird", "Harper Lee", "978-0-06-112008-4", 1960, "Fiction"),
            ("1984", "George Orwell", "978-0-452-28423-4", 1949, "Science Fiction"),
            ("Python Programming", "John Smith", "978-1-234-56789-0", 2023, "Education"),
            ("Data Structures", "Jane Doe", "978-1-234-56789-1", 2022, "Education"),
            ("Axulo Tech Guide", "Axulo Team", "978-1-234-56789-2", 2024, "Technology"),
            ("Digital Innovation", "Sarah Johnson", "978-1-234-56789-3", 2023, "Business")
        ]
        
        for title, author, isbn, year, genre in sample_books:
            self.book_manager.add_book(title, author, isbn, int(year), genre)
        
        # Add sample members
        sample_members = [
            ("Alice Johnson", "alice@email.com", "123 Main St"),
            ("Bob Smith", "bob@email.com", "456 Oak Ave"),
            ("Carol Davis", "carol@email.com", "789 Pine St"),
            ("David Wilson", "david@axulo.com", "321 Tech Park"),
            ("Emma Brown", "emma@email.com", "654 Elm St")
        ]
        
        for name, email, address in sample_members:
            self.member_manager.add_member(name, email, address)
        
        print("✅ Sample data added successfully by Axulo Inc System")
    
    def get_library_stats(self):
        """Get comprehensive library statistics"""
        book_stats = self.book_manager.get_system_stats()
        member_stats = self.member_manager.get_system_stats()
        transaction_stats = self.transaction_manager.get_system_stats()
        
        return {
            'company_info': self.company.get_company_info(),
            'book_statistics': book_stats,
            'member_statistics': member_stats,
            'transaction_statistics': transaction_stats,
            'transaction_count': len(self.transaction_manager.transactions),
            'system_uptime': f"Since {self._established_date.strftime('%Y-%m-%d')}"
        }
    
    def borrow_book(self, book_id, member_id):
        """Borrow a book from the library"""
        book = self.book_manager.find_book_by_id(book_id)
        member = self.member_manager.find_member_by_id(member_id)
        
        if not book:
            return False, "Book not found"
        
        if not member:
            return False, "Member not found"
        
        if not book.is_available:
            return False, "Book is already borrowed"
        
        # Borrow the book
        if book.borrow_book(member_id) and member.borrow_book(book_id):
            transaction = self.transaction_manager.create_transaction(
                member_id, book_id, "borrow"
            )
            return True, f"Book borrowed successfully. Transaction ID: {transaction.transaction_id}"
        
        return False, "Failed to borrow book"
    
    def return_book(self, book_id, member_id):
        """Return a book to the library"""
        book = self.book_manager.find_book_by_id(book_id)
        member = self.member_manager.find_member_by_id(member_id)
        
        if not book:
            return False, "Book not found"
        
        if not member:
            return False, "Member not found"
        
        if book.is_available:
            return False, "Book is already available"
        
        # Return the book
        if book.return_book() and member.return_book(book_id):
            transaction = self.transaction_manager.create_transaction(
                member_id, book_id, "return"
            )
            return True, f"Book returned successfully. Transaction ID: {transaction.transaction_id}"
        
        return False, "Failed to return book"
    
    def get_all_books(self):
        """Get all books with detailed information"""
        return [book.get_book_info() for book in self.book_manager.books]
    
    def get_all_members(self):
        """Get all members with detailed information"""
        return [member.get_member_info() for member in self.member_manager.members]
    
    def get_all_transactions(self):
        """Get all transactions with detailed information"""
        return [transaction.get_transaction_info() for transaction in self.transaction_manager.transactions]
    
    def search_books(self, query):
        """Search books by title or author"""
        results = []
        query = query.lower()
        
        for book in self.book_manager.books:
            if (query in book.title.lower() or 
                query in book.author.lower() or 
                query in book.genre.lower()):
                results.append(book.get_book_info())
        
        return results
    
    def get_member_activity(self, member_id):
        """Get member's borrowing history"""
        member = self.member_manager.find_member_by_id(member_id)
        if not member:
            return []
        
        transactions = self.transaction_manager.find_transactions_by_member(member_id)
        return [transaction.get_transaction_info() for transaction in transactions]


# Global instance for easy access
axulo_library = AxuloDigitalLibrary()

if __name__ == "__main__":
    # Test the library system
    library = AxuloDigitalLibrary()
    library.display_system_banner()
    library.add_sample_data()
    
    print("\n📊 Library Statistics:")
    stats = library.get_library_stats()
    for key, value in stats.items():
        if isinstance(value, dict):
            print(f"  {key}:")
            for k, v in value.items():
                print(f"    {k}: {v}")
        else:
            print(f"  {key}: {value}")
    
    print(f"\n🏢 {library.company.name} - {library.company.slogan}")
