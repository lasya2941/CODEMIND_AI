class Book:
    """Represents a book in the library system."""
    
    def __init__(self, isbn: str, title: str, author: str, total_copies: int = 1):
        if not isbn or not isinstance(isbn, str):
            raise ValueError("ISBN must be a non-empty string.")
        if not title or not isinstance(title, str):
            raise ValueError("Title must be a non-empty string.")
        if not author or not isinstance(author, str):
            raise ValueError("Author must be a non-empty string.")
        if not isinstance(total_copies, int) or total_copies < 1:
            raise ValueError("Total copies must be an integer greater than or equal to 1.")
            
        self.isbn = isbn.strip()
        self.title = title.strip()
        self.author = author.strip()
        self.total_copies = total_copies
        self.available_copies = total_copies

    def is_available(self) -> bool:
        """Check if there are available copies of the book."""
        return self.available_copies > 0

    def issue_copy(self) -> bool:
        """Issue a copy of the book if available."""
        if self.is_available():
            self.available_copies -= 1
            return True
        return False

    def return_copy(self) -> bool:
        """Return a copy of the book."""
        if self.available_copies < self.total_copies:
            self.available_copies += 1
            return True
        return False

    def to_dict(self) -> dict:
        """Convert book instance to a dictionary for persistence."""
        return {
            "isbn": self.isbn,
            "title": self.title,
            "author": self.author,
            "total_copies": self.total_copies,
            "available_copies": self.available_copies
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Book':
        """Create a Book instance from a dictionary."""
        book = cls(
            isbn=data["isbn"],
            title=data["title"],
            author=data["author"],
            total_copies=data["total_copies"]
        )
        book.available_copies = data["available_copies"]
        return book

    def __str__(self) -> str:
        status = f"Available: {self.available_copies}/{self.total_copies}"
        return f"[{self.isbn}] '{self.title}' by {self.author} - {status}"
