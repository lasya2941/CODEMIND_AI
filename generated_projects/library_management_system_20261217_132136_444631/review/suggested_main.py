import sys
from typing import Optional
from library import Library, LibraryException

def print_menu() -> None:
    """Prints the Library Management System menu."""
    print("\n=== Library Management System ===")
    print("1. Add New Book")
    print("2. View All Books")
    print("3. View Available Books")
    print("4. Search Books")
    print("5. Issue Book")
    print("6. Return Book")
    print("7. Track Issued Books")
    print("8. Exit")

def main() -> None:
    """Main execution loop for the Library Management System."""
    library = Library()

    while True:
        print_menu()
        try:
            choice = input("Enter your choice (1-8): ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting Library Management System. Goodbye!")
            sys.exit(0)

        try:
            if choice == '1':
                book_id = input("Enter Book ID: ").strip()
                if not book_id:
                    raise ValueError("Book ID cannot be empty.")
                title = input("Enter Title: ").strip()
                if not title:
                    raise ValueError("Title cannot be empty.")
                author = input("Enter Author: ").strip()
                if not author:
                    raise ValueError("Author cannot be empty.")
                category = input("Enter Category: ").strip()
                if not category:
                    raise ValueError("Category cannot be empty.")
                
                book = library.add_book(book_id, title, author, category)
                print(f"\nSuccess! Book added: {book.title} (ID: {book.book_id})")

            elif choice == '2':
                books = library.view_all_books()
                if not books:
                    print("\nNo books found in the library.")
                else:
                    print("\n--- All Books ---")
                    for b in books:
                        status = "Available" if b.is_available else "Issued"
                        print(f"ID: {b.book_id} | Title: {b.title} | Author: {b.author} | Category: {b.category} | Status: {status}")

            elif choice == '3':
                books = library.view_available_books()
                if not books:
                    print("\nNo available books found.")
                else:
                    print("\n--- Available Books ---")
                    for b in books:
                        print(f"ID: {b.book_id} | Title: {b.title} | Author: {b.author} | Category: {b.category}")

            elif choice == '4':
                query = input("Enter search query (ID, title, author, category): ").strip()
                if not query:
                    raise ValueError("Search query cannot be empty.")
                books = library.search_books(query)
                if not books:
                    print("\nNo matching books found.")
                else:
                    print("\n--- Search Results ---")
                    for b in books:
                        status = "Available" if b.is_available else "Issued"
                        print(f"ID: {b.book_id} | Title: {b.title} | Author: {b.author} | Category: {b.category} | Status: {status}")

            elif choice == '5':
                book_id = input("Enter Book ID to issue: ").strip()
                if not book_id:
                    raise ValueError("Book ID cannot be empty.")
                student_name = input("Enter Student Name: ").strip()
                if not student_name:
                    raise ValueError("Student Name cannot be empty.")
                student_id = input("Enter Student ID: ").strip()
                if not student_id:
                    raise ValueError("Student ID cannot be empty.")
                
                tx = library.issue_book(book_id, student_name, student_id)
                print(f"\nSuccess! Book issued. Transaction ID: {tx.transaction_id}")

            elif choice == '6':
                tx_id = input("Enter Transaction ID to return: ").strip()
                if not tx_id:
                    raise ValueError("Transaction ID cannot be empty.")
                
                tx = library.return_book(tx_id)
                print(f"\nSuccess! Book returned for transaction {tx.transaction_id}")

            elif choice == '7':
                transactions = library.get_active_transactions()
                if not transactions:
                    print("\nNo currently issued books.")
                else:
                    print("\n--- Active Issued Books ---")
                    for tx in transactions:
                        print(f"Tx ID: {tx.transaction_id} | Book ID: {tx.book_id} | Student: {tx.student_name} (ID: {tx.student_id}) | Issued On: {tx.issue_date}")

            elif choice == '8':
                print("Exiting Library Management System. Goodbye!")
                sys.exit(0)

            else:
                print("\nInvalid choice. Please enter a number between 1 and 8.")

        except LibraryException as e:
            print(f"\n[Library Error]: {e}")
        except ValueError as e:
            print(f"\n[Input Error]: {e}")
        except Exception as e:
            print(f"\n[Unexpected Error]: {e}")

if __name__ == '__main__':
    main()