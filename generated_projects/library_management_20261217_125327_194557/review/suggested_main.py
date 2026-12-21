import sys
from typing import Optional
from library.manager import LibraryManager


def print_menu() -> None:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. Search Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. View All Books")
    print("6. Exit")


def main() -> None:
    manager: LibraryManager = LibraryManager(storage_file="library_data.json")

    while True:
        try:
            print_menu()
            choice: str = input("Enter your choice (1-6): ").strip()

            if choice == "1":
                print("--- Add New Book ---")
                isbn: str = input("Enter ISBN: ").strip()
                title: str = input("Enter Title: ").strip()
                author: str = input("Enter Author: ").strip()
                copies_str: str = input("Enter Total Copies (default 1): ").strip()
                
                try:
                    copies: int = int(copies_str) if copies_str else 1
                    if copies <= 0:
                        raise ValueError("Total copies must be a positive integer greater than 0.")
                    book = manager.add_book(isbn, title, author, copies)
                    print(f"Success! Book added/updated: {book}")
                except ValueError as e:
                    print(f"Error: {e}")

            elif choice == "2":
                print("--- Search Books ---")
                query: str = input("Enter search query (title, author, or ISBN): ").strip()
                results = manager.search_books(query)
                if results:
                    print(f"Found {len(results)} matching book(s):")
                    for book in results:
                        print(f"  {book}")
                else:
                    print("No books found matching your query.")

            elif choice == "3":
                print("--- Issue Book ---")
                isbn = input("Enter ISBN of the book to issue: ").strip()
                try:
                    success: bool = manager.issue_book(isbn)
                    if success:
                        print("Book issued successfully!")
                    else:
                        print("Failed to issue book: No available copies left.")
                except KeyError as e:
                    print(f"Error: {e}")
                except ValueError as e:
                    print(f"Error: {e}")

            elif choice == "4":
                print("--- Return Book ---")
                isbn = input("Enter ISBN of the book to return: ").strip()
                try:
                    success = manager.return_book(isbn)
                    if success:
                        print("Book returned successfully!")
                    else:
                        print("Failed to return book: All copies are already in the library.")
                except KeyError as e:
                    print(f"Error: {e}")
                except ValueError as e:
                    print(f"Error: {e}")

            elif choice == "5":
                print("--- All Library Books ---")
                books = manager.get_all_books()
                if books:
                    for book in books:
                        print(f"  {book}")
                else:
                    print("The library is currently empty.")

            elif choice == "6":
                print("Exiting Library Management System. Goodbye!")
                sys.exit(0)

            else:
                print("Invalid choice. Please enter a number between 1 and 6.")

        except (KeyboardInterrupt, EOFError):
            print("\nExiting Library Management System. Goodbye!")
            sys.exit(0)


if __name__ == "__main__":
    main()