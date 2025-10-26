"""
Axulo Inc - Database Management Module
Library Management System
"""

import sqlite3
import json
from datetime import datetime


class AxuloDatabase:
    """Database management system - Axulo Inc Implementation"""
    
    def __init__(self, db_path="axulo_library.db"):
        self.db_path = db_path
        self.connection = None
        self._connect()
    
    def _connect(self):
        """Connect to SQLite database"""
        try:
            self.connection = sqlite3.connect(self.db_path)
            self.connection.row_factory = sqlite3.Row
            print(f"✓ Connected to Axulo Library Database: {self.db_path}")
        except sqlite3.Error as e:
            print(f"✗ Database connection failed: {e}")
    
    def initialize_tables(self):
        """Initialize database tables"""
        try:
            cursor = self.connection.cursor()
            
            # Books table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS books (
                    book_id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    isbn TEXT UNIQUE,
                    genre TEXT,
                    publication_year INTEGER,
                    is_available BOOLEAN DEFAULT 1,
                    date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    system_developer TEXT DEFAULT 'Axulo Inc'
                )
            ''')
            
            # Members table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS members (
                    member_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE,
                    address TEXT,
                    date_joined TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    is_active BOOLEAN DEFAULT 1,
                    borrowed_books TEXT DEFAULT '[]',
                    system_developer TEXT DEFAULT 'Axulo Inc'
                )
            ''')
            
            # Transactions table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS transactions (
                    transaction_id TEXT PRIMARY KEY,
                    member_id TEXT NOT NULL,
                    book_id TEXT NOT NULL,
                    transaction_type TEXT NOT NULL,
                    transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    due_date TIMESTAMP,
                    return_date TIMESTAMP,
                    status TEXT DEFAULT 'active',
                    system_developer TEXT DEFAULT 'Axulo Inc',
                    FOREIGN KEY (member_id) REFERENCES members (member_id),
                    FOREIGN KEY (book_id) REFERENCES books (book_id)
                )
            ''')
            
            self.connection.commit()
            print("✓ Database tables initialized successfully")
            
        except sqlite3.Error as e:
            print(f"✗ Table initialization failed: {e}")
    
    def save_book(self, book):
        """Save book to database"""
        try:
            cursor = self.connection.cursor()
            book_info = book.get_book_info()
            
            cursor.execute('''
                INSERT OR REPLACE INTO books 
                (book_id, title, author, isbn, genre, publication_year, is_available, system_developer)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                book_info['book_id'],
                book_info['title'],
                book_info['author'],
                book_info['isbn'],
                book_info['genre'],
                book_info['publication_year'],
                book_info['is_available'],
                book_info['system_developer']
            ))
            
            self.connection.commit()
            return True
        except sqlite3.Error as e:
            print(f"✗ Failed to save book: {e}")
            return False
    
    def save_member(self, member):
        """Save member to database"""
        try:
            cursor = self.connection.cursor()
            member_info = member.get_member_info()
            
            cursor.execute('''
                INSERT OR REPLACE INTO members 
                (member_id, name, email, address, date_joined, is_active, borrowed_books, system_developer)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                member_info['member_id'],
                member_info['name'],
                member_info['email'],
                member_info['address'],
                member_info['date_joined'],
                member_info['is_active'],
                json.dumps(member.borrowed_books),
                member_info['system_developer']
            ))
            
            self.connection.commit()
            return True
        except sqlite3.Error as e:
            print(f"✗ Failed to save member: {e}")
            return False
    
    def save_transaction(self, transaction):
        """Save transaction to database"""
        try:
            cursor = self.connection.cursor()
            transaction_info = transaction.get_transaction_info()
            
            cursor.execute('''
                INSERT INTO transactions 
                (transaction_id, member_id, book_id, transaction_type, transaction_date, due_date, return_date, status, system_developer)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                transaction_info['transaction_id'],
                transaction_info['member_id'],
                transaction_info['book_id'],
                transaction_info['transaction_type'],
                transaction_info['transaction_date'],
                transaction_info['due_date'],
                transaction_info['return_date'],
                transaction_info['status'],
                transaction_info['system_developer']
            ))
            
            self.connection.commit()
            return True
        except sqlite3.Error as e:
            print(f"✗ Failed to save transaction: {e}")
            return False
    
    def update_book_status(self, book_id, is_available):
        """Update book availability status"""
        try:
            cursor = self.connection.cursor()
            cursor.execute(
                'UPDATE books SET is_available = ? WHERE book_id = ?',
                (is_available, book_id)
            )
            self.connection.commit()
            return True
        except sqlite3.Error as e:
            print(f"✗ Failed to update book status: {e}")
            return False
    
    def update_transaction(self, transaction_id, updates):
        """Update transaction information"""
        try:
            cursor = self.connection.cursor()
            set_clause = ', '.join([f"{key} = ?" for key in updates.keys()])
            values = list(updates.values())
            values.append(transaction_id)
            
            cursor.execute(
                f'UPDATE transactions SET {set_clause} WHERE transaction_id = ?',
                values
            )
            self.connection.commit()
            return True
        except sqlite3.Error as e:
            print(f"✗ Failed to update transaction: {e}")
            return False
    
    def get_all_books(self):
        """Get all books from database"""
        try:
            cursor = self.connection.cursor()
            cursor.execute('SELECT * FROM books')
            books_data = []
            for row in cursor.fetchall():
                book_dict = dict(row)
                # Ensure all required fields are present
                if 'system_developer' not in book_dict:
                    book_dict['system_developer'] = 'Axulo Inc'
                books_data.append(book_dict)
            return books_data
        except sqlite3.Error as e:
            print(f"✗ Failed to fetch books: {e}")
            return []
    
    def get_all_members(self):
        """Get all members from database"""
        try:
            cursor = self.connection.cursor()
            cursor.execute('SELECT * FROM members')
            members_data = []
            for row in cursor.fetchall():
                member_dict = dict(row)
                # Ensure all required fields are present
                if 'system_developer' not in member_dict:
                    member_dict['system_developer'] = 'Axulo Inc'
                members_data.append(member_dict)
            return members_data
        except sqlite3.Error as e:
            print(f"✗ Failed to fetch members: {e}")
            return []
    
    def get_all_transactions(self):
        """Get all transactions from database"""
        try:
            cursor = self.connection.cursor()
            cursor.execute('SELECT * FROM transactions')
            return [dict(row) for row in cursor.fetchall()]
        except sqlite3.Error as e:
            print(f"✗ Failed to fetch transactions: {e}")
            return []
    
    def search_books(self, query):
        """Search books in database"""
        try:
            cursor = self.connection.cursor()
            cursor.execute('''
                SELECT * FROM books 
                WHERE title LIKE ? OR author LIKE ? OR genre LIKE ? OR isbn LIKE ?
            ''', (f'%{query}%', f'%{query}%', f'%{query}%', f'%{query}%'))
            return [dict(row) for row in cursor.fetchall()]
        except sqlite3.Error as e:
            print(f"✗ Search failed: {e}")
            return []
    
    def get_library_stats(self):
        """Get comprehensive library statistics"""
        try:
            cursor = self.connection.cursor()
            
            # Book statistics
            cursor.execute('SELECT COUNT(*) as total, SUM(is_available) as available FROM books')
            book_stats = cursor.fetchone()
            
            # Member statistics
            cursor.execute('SELECT COUNT(*) as total, SUM(is_active) as active FROM members')
            member_stats = cursor.fetchone()
            
            # Transaction statistics
            cursor.execute('''
                SELECT 
                    COUNT(*) as total,
                    SUM(CASE WHEN status = 'active' THEN 1 ELSE 0 END) as active,
                    SUM(CASE WHEN status = 'overdue' THEN 1 ELSE 0 END) as overdue
                FROM transactions
            ''')
            transaction_stats = cursor.fetchone()
            
            return {
                'books': {
                    'total': book_stats['total'],
                    'available': book_stats['available'],
                    'borrowed': book_stats['total'] - book_stats['available']
                },
                'members': {
                    'total': member_stats['total'],
                    'active': member_stats['active'],
                    'inactive': member_stats['total'] - member_stats['active']
                },
                'transactions': {
                    'total': transaction_stats['total'],
                    'active': transaction_stats['active'],
                    'overdue': transaction_stats['overdue']
                },
                'last_updated': datetime.now().isoformat()
            }
            
        except sqlite3.Error as e:
            print(f"✗ Failed to get statistics: {e}")
            return {}
    
    def backup_database(self, backup_path=None):
        """Create database backup"""
        if not backup_path:
            backup_path = f"axulo_library_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
        
        try:
            backup_conn = sqlite3.connect(backup_path)
            self.connection.backup(backup_conn)
            backup_conn.close()
            print(f"✓ Database backup created: {backup_path}")
            return True
        except sqlite3.Error as e:
            print(f"✗ Backup failed: {e}")
            return False
    
    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            print("✓ Database connection closed")
