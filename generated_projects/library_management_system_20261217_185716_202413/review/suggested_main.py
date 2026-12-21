import sys
from typing import Callable, Dict, Any, Optional
from library import Library


def get_int_input(prompt: str) -> int:
    """Prompts user for integer input with validation and handles EOF gracefully."""
    while True:
        try:
            value = input(prompt)
            return int(value.strip())
        except ValueError:
            print("[Error] Please enter a valid integer.")
        except (KeyboardInterrupt, EOFError):
            print("\nOperation cancelled.")
            sys.exit(0)


def get_optional_int_input(prompt: str) -> Optional[int]:
    """Prompts user for optional integer input (allows blank to skip)."""
    while True:
        try:
            qty_str = input(prompt).strip()
            if not qty_str:
                return None
            return int(qty_str)
        except ValueError:
            print("[Error] Please enter a valid integer or leave blank.")
        except (KeyboardInterrupt, EOFError):
            print("\nOperation cancelled.")
            sys.exit(0)


def get_safe_input(prompt: str) -> str:
    """Prompts user for text input and handles EOF gracefully."""
    try:
        return input(prompt).strip()
    except (KeyboardInterrupt, EOFError):
        print("\nOperation cancelled.")
        sys.exit(0)


class LibraryCLI:
    """Command Line Interface controller for the Library Management System."""

    def __init__(self):
        self.library = Library()
        self.choices: Dict[str, Callable[[], None]] = {
            '1': self.add_book,
            '2': self.display_books,
            '3': self.search_books,
            '4': self.issue_book,
            '5': self.return_book,
            '6': self.update_book,
            '7': self.delete_book,
            '8': self.exit_system
        }

    @staticmethod
    def print_header(title: str) -> None:
        print(f"\n--- {title} ---")

    @staticmethod
    def display_book_table(books: list) -> None:
        if not books:
            print("No books found.")
            return
        
        header = f"{'ID':<10} | {'Title':<25} | {'Author':<20} | {'Total':<6} | {'Available':<9}"
        print(header)
        print("-" * len(header))
        for b in books:
            print(f"{b.book_id:<10} | {b.title:<25} | {b.author:<20} | {b.quantity:<6} | {b.available_quantity:<9}")

    def add_book(self) -> None:
        self.print_header("Add New Book")
        book_id = get_safe_input("Enter Book ID: ")
        title = get_safe_input("Enter Book Title: ")
        author = get_safe_input("Enter Author Name: ")
        quantity = get_int_input("Enter Quantity: ")

        try:
            self.library.add_book(book_id, title, author, quantity)
            print(f"[Success] Book '{title}' added successfully!")
        except ValueError as e:
            print(f"[Error] {e}")

    def display_books(self) -> None:
        self.print_header("Available Books")
        books = self.library.get_all_books()
        self.display_book_table(books)

    def search_books(self) -> None:
        self.print_header("Search Books")
        query = get_safe_input("Enter Book ID or Title to search: ")
        try:
            results = self.library.search_books(query)
            if not results:
                print("[Info] No matching books found.")
            else:
                print(f"Found {len(results)} match(es):")
                self.display_book_table(results)
        except Exception as e:
            print(f"[Error] {e}")

    def issue_book(self) -> None:
        self.print_header("Issue Book")
        book_id = get_safe_input("Enter Book ID to issue: ")
        student_name = get_safe_input("Enter Student Name: ")
        
        if not student_name:
            print("[Error] Student name cannot be empty.")
            return

        try:
            self.library.issue_book(book_id, student_name)
            print(f"[Success] Book ID {book_id} issued to {student_name} successfully!")
        except (KeyError, ValueError) as e:
            print(f"[Error] {e}")

    def return_book(self) -> None:
        self.print_header("Return Book")
        book_id = get_safe_input("Enter Book ID to return: ")

        try:
            self.library.return_book(book_id)
            print(f"[Success] Book ID {book_id} returned successfully!")
        except (KeyError, ValueError) as e:
            print(f"[Error] {e}")

    def update_book(self) -> None:
        self.print_header("Update Book Details")
        book_id = get_safe_input("Enter Book ID to update: ")
        print("Leave blank to keep existing value.")
        
        new_title = get_safe_input("Enter new title (or press Enter): ")
        new_author = get_safe_input("Enter new author (or press Enter): ")
        
        title_arg = new_title if new_title else None
        author_arg = new_author if new_author else None
        qty_arg = get_optional_int_input("Enter new total quantity (or press Enter): ")

        try:
            self.library.update_book(book_id, title=title_arg, author=author_arg, quantity=qty_arg)
            print(f"[Success] Book ID {book_id} updated successfully!")
        except (KeyError, ValueError) as e:
            print(f"[Error] {e}")

    def delete_book(self) -> None:
        self.print_header("Delete Book")
        book_id = get_safe_input("Enter Book ID to delete: ")

        try:
            self.library.delete_book(book_id)
            print(f"[Success] Book ID {book_id} deleted successfully!")
        except (KeyError, ValueError) as e:
            print(f"[Error] {e}")

    @staticmethod
    def exit_system() -> None:
        print("Exiting Library Management System. Goodbye!")
        sys.exit(0)

    def run(self) -> None:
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

            choice = get_safe_input("Enter your choice (1-8): ")
            action = self.choices.get(choice)
            
            if action:
                action()
            else:
                print("[Error] Invalid choice! Please select an option between 1 and 8.")


def main():
    cli = LibraryCLI()
    cli.run()


if __name__ == '__main__':
    main()