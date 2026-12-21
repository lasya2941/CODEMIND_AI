"""CLI Entrypoint for the Library Management System."""

import sys
from typing import NoReturn
from library_management_system.library import Library
from library_management_system.exceptions import LibraryException


def print_menu() -> None:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. Register User")
    print("3. Search Books")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")


def main() -> None:
    library = Library()

    while True:
        try:
            print_menu()
            choice = input("Enter your choice (1-6): ").strip()

            if choice == "1":
                isbn = input("Enter ISBN: ").strip()
                if not isbn:
                    print("Error: ISBN cannot be empty.")
                    continue
                title = input("Enter Title: ").strip()
                if not title:
                    print("Error: Title cannot be empty.")
                    continue
                author = input("Enter Author: ").strip()
                if not author:
                    print("Error: Author cannot be empty.")
                    continue
                qty_str = input("Enter Quantity: ").strip()
                if not qty_str.isdigit() or int(qty_str) <= 0:
                    print("Error: Quantity must be a valid positive integer greater than zero.")
                    continue
                book = library.add_book(isbn, title, author, int(qty_str))
                print(f"Success! Added: {book.title} by {book.author}")

            elif choice == "2":
                user_id = input("Enter User ID: ").strip()
                if not user_id:
                    print("Error: User ID cannot be empty.")
                    continue
                name = input("Enter User Name: ").strip()
                if not name:
                    print("Error: User Name cannot be empty.")
                    continue
                user = library.register_user(user_id, name)
                print(f"Success! Registered user: {user.name} ({user.user_id})")

            elif choice == "3":
                query = input("Enter search query (Title, Author, or ISBN): ").strip()
                if not query:
                    print("Error: Search query cannot be empty.")
                    continue
                results = library.search_books(query)
                if not results:
                    print("No books found matching your query.")
                else:
                    print(f"\nFound {len(results)} book(s):")
                    for b in results:
                        print(f"- [{b.isbn}] {b.title} by {b.author} (Available: {b.available_quantity}/{b.total_quantity})")

            elif choice == "4":
                isbn = input("Enter ISBN of book to issue: ").strip()
                user_id = input("Enter User ID: ").strip()
                if not isbn or not user_id:
                    print("Error: ISBN and User ID cannot be empty.")
                    continue
                library.issue_book(isbn, user_id)
                print("Success! Book issued successfully.")

            elif choice == "5":
                isbn = input("Enter ISBN of book to return: ").strip()
                user_id = input("Enter User ID: ").strip()
                if not isbn or not user_id:
                    print("Error: ISBN and User ID cannot be empty.")
                    continue
                library.return_book(isbn, user_id)
                print("Success! Book returned successfully.")

            elif choice == "6":
                print("Exiting Library Management System. Goodbye!")
                sys.exit(0)
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")

        except (KeyboardInterrupt, EOFError):
            print("\nExiting Library Management System. Goodbye!")
            sys.exit(0)
        except LibraryException as e:
            print(f"Library Error: {e}")
        except ValueError as e:
            print(f"Input Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()