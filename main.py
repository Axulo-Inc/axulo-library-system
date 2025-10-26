"""
Axulo Inc - Library Management System CLI
Command-line interface for Axulo Digital Library
"""

from src.axulo_library import axulo_library

def display_menu():
    """Display Axulo Inc main menu"""
    print("\n" + "="*60)
    print(f"           AXULO INC LIBRARY MANAGEMENT SYSTEM")
    print("="*60)
    print("1. View System Information")
    print("2. Manage Books")
    print("3. Manage Members")
    print("4. View Transactions")
    print("5. Library Statistics")
    print("6. Add Sample Data")
    print("7. Exit")
    print("="*60)

def books_menu():
    """Books management menu"""
    print("\n" + "-"*40)
    print("        BOOKS MANAGEMENT - AXULO INC")
    print("-"*40)
    print("1. View All Books")
    print("2. View Available Books")
    print("3. View Borrowed Books")
    print("4. Add New Book")
    print("5. Back to Main Menu")

def members_menu():
    """Members management menu"""
    print("\n" + "-"*40)
    print("       MEMBERS MANAGEMENT - AXULO INC")
    print("-"*40)
    print("1. View All Members")
    print("2. View Active Members")
    print("3. View Inactive Members")
    print("4. Add New Member")
    print("5. Back to Main Menu")

def main():
    """Main CLI application"""
    # Display Axulo Inc welcome banner
    axulo_library.display_system_banner()
    
    # Add sample data
    axulo_library.add_sample_data()
    
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == '1':
            # System Information
            info = axulo_library.get_system_info()
            print(f"\n🏢 {info['system_name']}")
            print(f"💡 Developed by: {info['developed_by']}")
            print(f"🚀 Version: {info['system_version']}")
            print(f"📅 Established: {info['established_date']}")
            print(f"📚 Total Books: {info['total_books']}")
            print(f"👥 Total Members: {info['total_members']}")
            print(f"📊 Total Transactions: {info['total_transactions']}")
            
        elif choice == '2':
            # Books Management
            while True:
                books_menu()
                book_choice = input("\nEnter your choice (1-5): ").strip()
                
                if book_choice == '1':
                    books = axulo_library.book_manager.books
                    print(f"\n{'ID':<10} {'Title':<25} {'Author':<20} {'Status':<10}")
                    print("-"*65)
                    for book in books:
                        status = "Available" if book.is_available else "Borrowed"
                        print(f"{book.book_id:<10} {book.title:<25} {book.author:<20} {status:<10}")
                        
                elif book_choice == '2':
                    books = axulo_library.book_manager.get_available_books()
                    print(f"\nAVAILABLE BOOKS - AXULO INC LIBRARY")
                    print(f"{'ID':<10} {'Title':<25} {'Author':<20}")
                    print("-"*55)
                    for book in books:
                        print(f"{book.book_id:<10} {book.title:<25} {book.author:<20}")
                        
                elif book_choice == '3':
                    books = axulo_library.book_manager.get_borrowed_books()
                    print(f"\nBORROWED BOOKS - AXULO INC LIBRARY")
                    print(f"{'ID':<10} {'Title':<25} {'Author':<20}")
                    print("-"*55)
                    for book in books:
                        print(f"{book.book_id:<10} {book.title:<25} {book.author:<20}")
                        
                elif book_choice == '4':
                    print("\nADD NEW BOOK - AXULO INC")
                    title = input("Enter book title: ")
                    author = input("Enter author: ")
                    isbn = input("Enter ISBN: ")
                    year = input("Enter publication year: ")
                    genre = input("Enter genre: ")
                    
                    book = axulo_library.book_manager.add_book(title, author, isbn, int(year), genre)
                    print(f"✅ Book added successfully! ID: {book.book_id}")
                    
                elif book_choice == '5':
                    break
                else:
                    print("❌ Invalid choice. Please try again.")
                    
        elif choice == '3':
            # Members Management
            while True:
                members_menu()
                member_choice = input("\nEnter your choice (1-5): ").strip()
                
                if member_choice == '1':
                    members = axulo_library.member_manager.members
                    print(f"\n{'ID':<10} {'Name':<20} {'Email':<25} {'Status':<10}")
                    print("-"*65)
                    for member in members:
                        status = "Active" if member.is_active else "Inactive"
                        print(f"{member.member_id:<10} {member.name:<20} {member.email:<25} {status:<10}")
                        
                elif member_choice == '2':
                    members = axulo_library.member_manager.get_active_members()
                    print(f"\nACTIVE MEMBERS - AXULO INC LIBRARY")
                    print(f"{'ID':<10} {'Name':<20} {'Email':<25}")
                    print("-"*55)
                    for member in members:
                        print(f"{member.member_id:<10} {member.name:<20} {member.email:<25}")
                        
                elif member_choice == '3':
                    members = axulo_library.member_manager.get_inactive_members()
                    print(f"\nINACTIVE MEMBERS - AXULO INC LIBRARY")
                    print(f"{'ID':<10} {'Name':<20} {'Email':<25}")
                    print("-"*55)
                    for member in members:
                        print(f"{member.member_id:<10} {member.name:<20} {member.email:<25}")
                        
                elif member_choice == '4':
                    print("\nADD NEW MEMBER - AXULO INC")
                    name = input("Enter member name: ")
                    email = input("Enter email: ")
                    address = input("Enter address: ")
                    
                    member = axulo_library.member_manager.add_member(name, email, address)
                    print(f"✅ Member added successfully! ID: {member.member_id}")
                    
                elif member_choice == '5':
                    break
                else:
                    print("❌ Invalid choice. Please try again.")
                    
        elif choice == '4':
            # Transactions
            transactions = axulo_library.transaction_manager.get_recent_transactions(10)
            print(f"\nRECENT TRANSACTIONS - AXULO INC LIBRARY")
            print(f"{'ID':<10} {'Type':<10} {'Member ID':<10} {'Book ID':<10} {'Date':<20}")
            print("-"*60)
            for transaction in transactions:
                print(f"{transaction.transaction_id:<10} {transaction.transaction_type:<10} {transaction.member_id:<10} {transaction.book_id:<10} {transaction.transaction_date.strftime('%Y-%m-%d %H:%M'):<20}")
                
        elif choice == '5':
            # Statistics
            stats = axulo_library.get_library_stats()
            print(f"\nLIBRARY STATISTICS - AXULO INC")
            print(f"📚 Books: {stats['book_statistics']['total_books']} total, {stats['book_statistics']['available_books']} available, {stats['book_statistics']['borrowed_books']} borrowed")
            print(f"👥 Members: {stats['member_statistics']['total_members']} total, {stats['member_statistics']['active_members']} active, {stats['member_statistics']['inactive_members']} inactive")
            print(f"📊 Transactions: {stats['transaction_count']} total")
            print(f"🕒 System Uptime: {stats['system_uptime']}")
            
        elif choice == '6':
            # Add sample data
            axulo_library.add_sample_data()
            print("✅ Sample data added successfully by Axulo Inc System!")
            
        elif choice == '7':
            print(f"\nThank you for using {axulo_library.company.name} Library System!")
            print(f"{axulo_library.company.slogan}")
            break
            
        else:
            print("❌ Invalid choice. Please enter a number between 1-7.")

if __name__ == '__main__':
    main()
