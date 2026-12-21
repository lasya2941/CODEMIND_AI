"""CLI Entrypoint for the Library Management System."""

import sys
from library_management_system.library import Library
from library_management_system.exceptions import LibraryException


def print_menu():
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. Register User")
    print("3. Search Books")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")


def main():
    library = Library()

    while True:
        print_menu()
        choice = input("Enter your choice (1-6): ").strip()

        try:
            if choice == "1":
                isbn = input("Enter ISBN: ")
                title = input("Enter Title: ")
                author = input("Enter Author: ")
                qty_str = input("Enter Quantity: ")
                if not qty_str.isdigit():
                    print("Error: Quantity must be a valid positive integer.")
                    continue
                book = library.add_book(isbn, title, author, int(qty_str))
                print(f"Success! Added: {book.title} by {book.author}")

            elif choice == "2":
                user_id = input("Enter User ID: ")
                name = input("Enter User Name: ")
                user = library.register_user(user_id, name)
                print(f"Success! Registered user: {user.name} ({user.user_id})")

            elif choice == "3":
                query = input("Enter search query (Title, Author, or ISBN): ")
                results = library.search_books(query)
                if not results:
                    print("No books found matching your query.")
                else:
                    print(f"\nFound {len(results)} book(s):")
                    for b in results:
                        print(f"- [{b.isbn}] {b.title} by {b.author} (Available: {b.available_quantity}/{b.total_quantity})")

            elif choice == "4":
                isbn = input("Enter ISBN of book to issue: ")
                user_id = input("Enter User ID: ")
                library.issue_book(isbn, user_id)
                print("Success! Book issued successfully.")

            elif choice == "5":
                isbn = input("Enter ISBN of book to return: ")
                user_id = input("Enter User ID: ")
                library.return_book(isbn, user_id)
                print("Success! Book returned successfully.")

            elif choice == "6":
                print("Exiting Library Management System. Goodbye!")
                sys.exit(0)
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")

        except LibraryException as e:
            print(f"Library Error: {e}")
        except ValueError as e:
            print(f"Input Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
