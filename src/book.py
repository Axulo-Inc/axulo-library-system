"""
Axulo Inc - Book Management Module
Library Management System
"""

import uuid


class Book:
    """Library book class - Axulo Inc Standard"""
    
    def __init__(self, title, author, isbn, genre, publication_year):
        self._book_id = str(uuid.uuid4())[:8].upper()
        self._title = title
        self._author = author
        self._isbn = isbn
        self._genre = genre
        self._publication_year = publication_year
        self._is_available = True
        self._system_developer = "Axulo Inc"
    
    # Property getters for encapsulation
    @property
    def book_id(self):
        return self._book_id
    
    @property
    def title(self):
        return self._title
    
    @property
    def author(self):
        return self._author
    
    @property
    def isbn(self):
        return self._isbn
    
    @property
    def genre(self):
        return self._genre
    
    @property
    def publication_year(self):
        return self._publication_year
    
    @property
    def is_available(self):
        return self._is_available
    
    @property
    def system_developer(self):
        return self._system_developer
    
    def borrow(self):
        """Mark book as borrowed"""
        if self._is_available:
            self._is_available = False
            return True
        return False
    
    def return_book(self):
        """Mark book as returned/available"""
        self._is_available = True
        return True
    
    def get_book_info(self):
        """Get complete book information"""
        return {
            'book_id': self._book_id,
            'title': self._title,
            'author': self._author,
            'isbn': self._isbn,
            'genre': self._genre,
            'publication_year': self._publication_year,
            'is_available': self._is_available,
            'system_developer': self._system_developer
        }
    
    def __str__(self):
        status = "Available" if self._is_available else "Borrowed"
        return f"[{self._book_id}] {self._title} by {self._author} - {status}"


class AxuloBookManager:
    """Book management system - Axulo Inc Implementation"""
    
    def __init__(self):
        self.books = []
        self._system_name = "Axulo Inc Book Management"
    
    def add_book(self, title, author, isbn, genre, publication_year):
        """Add a new book to the library"""
        book = Book(title, author, isbn, genre, publication_year)
        self.books.append(book)
        return book
    
    def find_book_by_id(self, book_id):
        """Find book by ID"""
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None
    
    def search_books(self, query):
        """Search books by title, author, or genre"""
        query = query.lower()
        results = []
        for book in self.books:
            if (query in book.title.lower() or 
                query in book.author.lower() or 
                query in book.genre.lower()):
                results.append(book)
        return results
    
    def get_available_books(self):
        """Get all available books"""
        return [book for book in self.books if book.is_available]
    
    def get_borrowed_books(self):
        """Get all borrowed books"""
        return [book for book in self.books if not book.is_available]
    
    def get_system_stats(self):
        """Get book statistics"""
        total_books = len(self.books)
        available_books = len(self.get_available_books())
        borrowed_books = len(self.get_borrowed_books())
        
        return {
            'total_books': total_books,
            'available_books': available_books,
            'borrowed_books': borrowed_books,
            'system_name': self._system_name
        }
