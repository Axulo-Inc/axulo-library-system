"""
Axulo Inc - Library Management System Web Application
Flask web interface for Axulo Digital Library
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from src.axulo_library import axulo_library
import os

app = Flask(__name__)
app.secret_key = 'axulo-library-secret-key-2024'

# Initialize the library system
library = axulo_library

@app.route('/')
def index():
    """Axulo Inc - Library Homepage"""
    system_info = library.get_system_info()
    return render_template('index.html', system_info=system_info, library=library)

@app.route('/dashboard')
def dashboard():
    """Axulo Inc - Library Dashboard"""
    stats = library.get_library_stats()
    recent_books = library.book_manager.books[-5:] if library.book_manager.books else []
    recent_members = library.member_manager.members[-5:] if library.member_manager.members else []
    
    return render_template('dashboard.html', 
                         stats=stats, 
                         recent_books=recent_books,
                         recent_members=recent_members,
                         library=library)

@app.route('/books')
def books():
    """Axulo Inc - Books Management"""
    all_books = library.book_manager.books
    available_books = library.book_manager.get_available_books()
    borrowed_books = library.book_manager.get_borrowed_books()
    
    return render_template('books.html',
                         all_books=all_books,
                         available_books=available_books,
                         borrowed_books=borrowed_books,
                         library=library)

@app.route('/members')
def members():
    """Axulo Inc - Members Management"""
    all_members = library.member_manager.members
    active_members = library.member_manager.get_active_members()
    inactive_members = library.member_manager.get_inactive_members()
    
    return render_template('members.html',
                         all_members=all_members,
                         active_members=active_members,
                         inactive_members=inactive_members,
                         library=library)

@app.route('/transactions')
def transactions():
    """Axulo Inc - Transactions View"""
    all_transactions = library.transaction_manager.transactions
    recent_transactions = library.transaction_manager.get_recent_transactions(10)
    
    return render_template('transactions.html',
                         all_transactions=all_transactions,
                         recent_transactions=recent_transactions,
                         library=library)

# API Routes
@app.route('/api/system-info')
def api_system_info():
    """Axulo Inc - System Information API"""
    return jsonify(library.get_system_info())

@app.route('/api/stats')
def api_stats():
    """Axulo Inc - Library Statistics API"""
    return jsonify(library.get_library_stats())

@app.route('/api/books')
def api_books():
    """Axulo Inc - Books API"""
    books_data = [book.get_book_info() for book in library.book_manager.books]
    return jsonify(books_data)

@app.route('/api/members')
def api_members():
    """Axulo Inc - Members API"""
    members_data = [member.get_member_info() for member in library.member_manager.members]
    return jsonify(members_data)

@app.route('/api/transactions')
def api_transactions():
    """Axulo Inc - Transactions API"""
    transactions_data = [transaction.get_transaction_info() for transaction in library.transaction_manager.transactions]
    return jsonify(transactions_data)

@app.route('/api/add-sample-data', methods=['POST'])
def api_add_sample_data():
    """Axulo Inc - Add Sample Data API"""
    library.add_sample_data()
    return jsonify({"message": "Sample data added successfully by Axulo Inc System"})

@app.route('/api/borrow-book', methods=['POST'])
def api_borrow_book():
    """Axulo Inc - Borrow Book API"""
    data = request.get_json()
    book_id = data.get('book_id')
    member_id = data.get('member_id')
    
    success, message = library.borrow_book(book_id, member_id)
    return jsonify({"success": success, "message": message})

@app.route('/api/return-book', methods=['POST'])
def api_return_book():
    """Axulo Inc - Return Book API"""
    data = request.get_json()
    book_id = data.get('book_id')
    member_id = data.get('member_id')
    
    success, message = library.return_book(book_id, member_id)
    return jsonify({"success": success, "message": message})

if __name__ == '__main__':
    # Add sample data for demonstration
    library.add_sample_data()
    
    # Display Axulo Inc banner
    library.display_system_banner()
    
    print(f"🚀 {library.company.name} Library System starting...")
    print(f"💡 {library.company.slogan}")
    print(f"🌐 Access the system at: http://localhost:5000")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
