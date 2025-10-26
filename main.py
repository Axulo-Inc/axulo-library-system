"""
Axulo Digital Library - Main Application
Library Management System by Axulo Inc
"""

from src.axulo_library import AxuloLibrarySystem
from src.axulo_brand import AxuloBrand, AxuloCompany, AxuloProject
import sys


def main():
    """Main application entry point"""
    # Display enhanced Axulo Inc welcome
    AxuloBrand.display_welcome()
    
    # Show company info
    company = AxuloCompany()
    project = AxuloProject()
    
    print("\n" + "="*60)
    print("AXULO INC - COMPANY INFORMATION")
    print("="*60)
    print(f"Company: {company.name}")
    print(f"Slogan: {company.slogan}")
    print(f"Project: {project.project_name}")
    print(f"Version: {company.version}")
    print("="*60)
    
    # Initialize library system
    library = AxuloLibrarySystem()
    
    # Demo the system
    demo_library_system(library)
    
    # Show system overview
    print("\n" + "="*60)
    print("SYSTEM OVERVIEW")
    print("="*60)
    print(library)
    
    # Export data
    export_data = library.export_data()
    print("\n" + "="*60)
    print("SYSTEM DATA EXPORT")
    print("="*60)
    print(export_data)


def demo_library_system(library):
    """Demonstrate the library system functionality"""
    print("\n" + "="*60)
    print("DEMONSTRATING AXULO LIBRARY SYSTEM")
    print("="*60)
    
    # Add sample books
    print("\n📚 ADDING SAMPLE BOOKS...")
    books = [
        ("Things Fall Apart", "Chinua Achebe", "9780385474542", "African Literature", 1958),
        ("Half of a Yellow Sun", "Chimamanda Ngozi Adichie", "9780007200283", "Historical Fiction", 2006),
        ("Nervous Conditions", "Tsitsi Dangarembga", "9780954702335", "Coming-of-Age", 1988),
        ("The River Between", "Ngũgĩ wa Thiong'o", "9780435905484", "African Literature", 1965),
        ("So Long a Letter", "Mariama Bâ", "9780435919887", "Epistolary Novel", 1979)
    ]
    
    for title, author, isbn, genre, year in books:
        book = library.add_new_book(title, author, isbn, genre, year)
        print(f"  ✓ Added: {book.title} by {book.author}")
    
    # Register sample members with authentic African names
    print("\n👥 REGISTERING LIBRARY MEMBERS...")
    members = [
        ("Itumeleng Motsoahae", "itumeleng@motsoahae.co.za", "123 Heritage Road, Pretoria"),
        ("Lerato Maseko", "lerato.maseko@email.com", "456 Royal Avenue, Johannesburg"),
        ("Thabang Ndlovu", "thabang.ndlovu@email.com", "789 Wisdom Street, Cape Town"),
        ("Naledi Khumalo", "naledi.khumalo@email.com", "321 Knowledge Lane, Durban"),
        ("Kgosi Modise", "kgosi.modise@email.com", "654 Culture Road, Bloemfontein")
    ]
    
    for name, email, address in members:
        member = library.register_new_member(name, email, address)
        print(f"  ✓ Registered: {member.name} ({member.member_id})")
    
    # Demonstrate borrowing
    print("\n🔄 DEMONSTRATING BOOK BORROWING...")
    members_list = library.member_manager.get_active_members()
    books_list = library.book_manager.get_available_books()
    
    if len(members_list) >= 2 and len(books_list) >= 2:
        # Itumeleng Motsoahae borrows Things Fall Apart
        result1 = library.borrow_book(members_list[0].member_id, books_list[0].book_id)
        print(f"  {result1['message']}")
        
        # Lerato Maseko borrows Half of a Yellow Sun
        result2 = library.borrow_book(members_list[1].member_id, books_list[1].book_id)
        print(f"  {result2['message']}")
    
    # Show system stats
    print("\n📊 SYSTEM STATISTICS:")
    stats = library.get_system_overview()
    print(f"  Books: {stats['books']['total_books']} total, {stats['books']['available_books']} available")
    print(f"  Members: {stats['members']['total_members']} total, {stats['members']['active_members']} active")
    print(f"  Transactions: {stats['transactions']['total_transactions']} total")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️  Axulo Library System shutdown gracefully.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        sys.exit(1)
