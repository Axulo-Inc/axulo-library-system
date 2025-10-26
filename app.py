"""
Axulo Digital Library - Web Application
Flask-based web interface for Axulo Inc Library Management System
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
from src.axulo_library import AxuloLibrarySystem
from src.axulo_brand import AxuloBrand
import json
import os

app = Flask(__name__)
app.secret_key = 'axulo_library_secret_2024'

# Initialize Axulo Library System
library = AxuloLibrarySystem()

def enhance_stats_data(stats):
    """Enhance stats data with additional information for the dashboard"""
    enhanced_stats = stats.copy()
    
    # Add recent books (last 3)
    enhanced_stats['books']['recent_books'] = [
        book.get_book_info() for book in library.book_manager.books[-3:]
    ][::-1]  # Reverse to show newest first
    
    # Add recent members (last 3)
    enhanced_stats['members']['recent_members'] = [
        member.get_member_info() for member in library.member_manager.members[-3:]
    ][::-1]  # Reverse to show newest first
    
    return enhanced_stats

@app.route('/')
def index():
    """Axulo Library Dashboard"""
    system_info = library.get_system_overview()
    return render_template('index.html', 
                         system_info=system_info,
                         brand=AxuloBrand)

@app.route('/dashboard')
def dashboard():
    """Main Dashboard"""
    stats = library.get_system_overview()
    enhanced_stats = enhance_stats_data(stats)
    return render_template('dashboard.html',
                         stats=enhanced_stats,
                         brand=AxuloBrand)

@app.route('/books')
def books():
    """Books Management"""
    books_list = library.book_manager.books
    return render_template('books.html',
                         books=books_list,
                         brand=AxuloBrand)

@app.route('/members')
def members():
    """Members Management"""
    members_list = library.member_manager.members
    return render_template('members.html',
                         members=members_list,
                         brand=AxuloBrand)

@app.route('/transactions')
def transactions():
    """Transactions Management"""
    transactions_list = library.transaction_manager.transactions
    # Get data for modals
    members_data = [member.get_member_info() for member in library.member_manager.members]
    books_data = [book.get_book_info() for book in library.book_manager.books]
    
    return render_template('transactions.html',
                         transactions=transactions_list,
                         transactions_page_members=members_data,
                         transactions_page_books=books_data,
                         brand=AxuloBrand)

# API Routes
@app.route('/api/books', methods=['GET', 'POST'])
def api_books():
    """Books API"""
    if request.method == 'POST':
        data = request.json
        book = library.add_new_book(
            title=data['title'],
            author=data['author'],
            isbn=data.get('isbn', ''),
            genre=data.get('genre', ''),
            publication_year=data.get('publication_year', 2024)
        )
        return jsonify({'success': True, 'book': book.get_book_info()})
    
    books_data = [book.get_book_info() for book in library.book_manager.books]
    return jsonify(books_data)

@app.route('/api/members', methods=['GET', 'POST'])
def api_members():
    """Members API"""
    if request.method == 'POST':
        data = request.json
        member = library.register_new_member(
            name=data['name'],
            email=data['email'],
            address=data.get('address', '')
        )
        return jsonify({'success': True, 'member': member.get_member_info()})
    
    members_data = [member.get_member_info() for member in library.member_manager.members]
    return jsonify(members_data)

@app.route('/api/transactions', methods=['GET'])
def api_transactions():
    """Transactions API"""
    transactions_data = [txn.get_transaction_info() for txn in library.transaction_manager.transactions]
    return jsonify(transactions_data)

@app.route('/api/borrow', methods=['POST'])
def api_borrow():
    """Borrow Book API"""
    data = request.json
    result = library.borrow_book(data['member_id'], data['book_id'])
    return jsonify(result)

@app.route('/api/return', methods=['POST'])
def api_return():
    """Return Book API"""
    data = request.json
    result = library.return_book(data['member_id'], data['book_id'])
    return jsonify(result)

@app.route('/api/search/books')
def api_search_books():
    """Search Books API"""
    query = request.args.get('q', '')
    results = library.search_books(query)
    return jsonify([book.get_book_info() for book in results])

@app.route('/api/stats')
def api_stats():
    """System Statistics API"""
    stats = library.get_system_overview()
    enhanced_stats = enhance_stats_data(stats)
    return jsonify(enhanced_stats)

@app.route('/api/export')
def api_export():
    """Export Data API"""
    format_type = request.args.get('format', 'json')
    data = library.export_data(format_type)
    return jsonify(json.loads(data) if format_type == 'json' else data)

if __name__ == '__main__':
    print(AxuloBrand.get_header())
    print("Starting Axulo Digital Library Web Interface...")
    app.run(host='0.0.0.0', port=5000, debug=True)
