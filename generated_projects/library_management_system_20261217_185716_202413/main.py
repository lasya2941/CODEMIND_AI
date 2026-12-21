import sys
from library import Library


def get_int_input(prompt: str) -> int:
    """Prompts user for integer input with validation."""
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("[Error] Please enter a valid integer.")


def get_optional_int_input(prompt: str) -> int | None:
    """Prompts user for optional integer input (allows blank to skip)."""
    while True:
        qty_str = input(prompt).strip()
        if not qty_str:
            return None
        try:
            return int(qty_str)
        except ValueError:
            print("[Error] Please enter a valid integer or leave blank.")


def main():
    library = Library()

    while True:
        print("\n===============================")
        print("   LIBRARY MANAGEMENT SYSTEM   ")
        print("===============================")
        print("1. Add Book")
        print("2. Display All Books")
        print("3. Search Book (by ID or Title)")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Update Book Details/Quantity")
        print("7. Delete Book")
        print("8. Exit")
        print("-------------------------------")

        choice = input("Enter your choice (1-8): ").strip()

        if choice == '1':
            print("--- Add New Book ---")
            book_id = input("Enter Book ID: ").strip()
            title = input("Enter Book Title: ").strip()
            author = input("Enter Author Name: ").strip()
            quantity = get_int_input("Enter Quantity: ")

            try:
                library.add_book(book_id, title, author, quantity)
                print(f"[Success] Book '{title}' added successfully!")
            except ValueError as e:
                print(f"[Error] {e}")

        elif choice == '2':
            print("--- Available Books ---")
            books = library.get_all_books()
            if not books:
                print("No books in the library.")
            else:
                print(f"{'ID':<10} | {'Title':<25} | {'Author':<20} | {'Total':<6} | {'Available':<9}")
                print("-" * 80)
                for b in books:
                    print(f"{b.book_id:<10} | {b.title:<25} | {b.author:<20} | {b.quantity:<6} | {b.available_quantity:<9}")

        elif choice == '3':
            print("--- Search Books ---")
            query = input("Enter Book ID or Title to search: ").strip()
            try:
                results = library.search_books(query)
                if not results:
                    print("[Info] No matching books found.")
                else:
                    print(f"Found {len(results)} match(es):")
                    print(f"{'ID':<10} | {'Title':<25} | {'Author':<20} | {'Total':<6} | {'Available':<9}")
                    print("-" * 80)
                    for b in results:
                        print(f"{b.book_id:<10} | {b.title:<25} | {b.author:<20} | {b.quantity:<6} | {b.available_quantity:<9}")
            except Exception as e:
                print(f"[Error] {e}")

        elif choice == '4':
            print("--- Issue Book ---")
            book_id = input("Enter Book ID to issue: ").strip()
            student_name = input("Enter Student Name: ").strip()
            if not student_name:
                print("[Error] Student name cannot be empty.")
                continue

            try:
                library.issue_book(book_id, student_name)
                print(f"[Success] Book ID {book_id} issued to {student_name} successfully!")
            except (KeyError, ValueError) as e:
                print(f"[Error] {e}")

        elif choice == '5':
            print("--- Return Book ---")
            book_id = input("Enter Book ID to return: ").strip()

            try:
                library.return_book(book_id)
                print(f"[Success] Book ID {book_id} returned successfully!")
            except (KeyError, ValueError) as e:
                print(f"[Error] {e}")

        elif choice == '6':
            print("--- Update Book Details ---")
            book_id = input("Enter Book ID to update: ").strip()
            print("Leave blank to keep existing value.")
            new_title = input("Enter new title (or press Enter): ").strip()
            new_author = input("Enter new author (or press Enter): ").strip()
            
            title_arg = new_title if new_title else None
            author_arg = new_author if new_author else None
            qty_arg = get_optional_int_input("Enter new total quantity (or press Enter): ")

            try:
                library.update_book(book_id, title=title_arg, author=author_arg, quantity=qty_arg)
                print(f"[Success] Book ID {book_id} updated successfully!")
            except (KeyError, ValueError) as e:
                print(f"[Error] {e}")

        elif choice == '7':
            print("--- Delete Book ---")
            book_id = input("Enter Book ID to delete: ").strip()

            try:
                library.delete_book(book_id)
                print(f"[Success] Book ID {book_id} deleted successfully!")
            except (KeyError, ValueError) as e:
                print(f"[Error] {e}")

        elif choice == '8':
            print("Exiting Library Management System. Goodbye!")
            sys.exit(0)
        else:
            print("[Error] Invalid choice! Please select an option between 1 and 8.")


if __name__ == '__main__':
    main()