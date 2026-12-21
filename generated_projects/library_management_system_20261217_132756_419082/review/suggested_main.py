from typing import Optional
from library import Library


def main() -> None:
    library: Library = Library()
    
    while True:
        print("\n--- Library Management System ---")
        print("1. Add Book")
        print("2. Register Member")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. View Books")
        print("6. View Members")
        print("7. Exit")
        
        choice: str = input("Enter your choice (1-7): ").strip()
        
        try:
            if choice == "1":
                isbn: str = input("Enter ISBN: ").strip()
                title: str = input("Enter Title: ").strip()
                author: str = input("Enter Author: ").strip()
                copies_str: str = input("Enter Total Copies: ").strip()
                
                if copies_str:
                    copies: int = int(copies_str)
                    if copies < 0:
                        raise ValueError("Total copies cannot be negative.")
                else:
                    copies = 1
                    
                library.add_book(isbn, title, author, copies)
                print("Book added successfully.")
                
            elif choice == "2":
                member_id: str = input("Enter Member ID: ").strip()
                name: str = input("Enter Name: ").strip()
                email: str = input("Enter Email: ").strip()
                library.add_member(member_id, name, email)
                print("Member registered successfully.")
                
            elif choice == "3":
                member_id = input("Enter Member ID: ").strip()
                isbn = input("Enter Book ISBN: ").strip()
                library.borrow_book(member_id, isbn)
                print("Book borrowed successfully.")
                
            elif choice == "4":
                member_id = input("Enter Member ID: ").strip()
                isbn = input("Enter Book ISBN: ").strip()
                library.return_book(member_id, isbn)
                print("Book returned successfully.")
                
            elif choice == "5":
                print("\n--- Books Catalog ---")
                if not library.books:
                    print("No books in the library.")
                for book in library.books.values():
                    print(f"ISBN: {book.isbn} | Title: {book.title} | Author: {book.author} | Available: {book.available_copies}/{book.total_copies}")
                    
            elif choice == "6":
                print("\n--- Members List ---")
                if not library.members:
                    print("No members registered.")
                for member in library.members.values():
                    print(f"ID: {member.member_id} | Name: {member.name} | Email: {member.email} | Borrowed Books: {len(member.borrowed_books)}")
                    
            elif choice == "7":
                print("Exiting Library Management System. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")
                
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()