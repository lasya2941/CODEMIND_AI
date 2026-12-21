"""Custom exceptions for the Library Management System."""


class LibraryException(Exception):
    """Base exception for all library-related errors."""
    pass


class BookNotFoundError(LibraryException):
    """Raised when a book cannot be found in the library."""
    pass


class BookAlreadyExistsError(LibraryException):
    """Raised when trying to add a book with an ISBN that already exists."""
    pass


class OutOfStockError(LibraryException):
    """Raised when trying to issue a book that has zero available copies."""
    pass


class UserNotFoundError(LibraryException):
    """Raised when a user cannot be found."""
    pass


class UserAlreadyExistsError(LibraryException):
    """Raised when trying to register a user ID that already exists."""
    pass


class InvalidOperationError(LibraryException):
    """Raised when an operation like returning an unissued book is attempted."""
    pass
