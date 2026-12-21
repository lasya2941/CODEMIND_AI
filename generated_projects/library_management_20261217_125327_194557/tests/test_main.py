import os
import unittest
from library.book import Book
from library.manager import LibraryManager


class TestBook(unittest.TestCase):

    def test_book_creation_valid(self):
        book = Book("12345", "Python Programming", "John Doe", 3)
        self.assertEqual(book.isbn, "12345")
        self.assertEqual(book.title, "Python Programming")
        self.assertEqual(book.author, "John Doe")
        self.assertEqual(book.total_copies, 3)
        self.assertEqual(book.available_copies, 3)
        self.assertTrue(book.is_available())

    def test_book_creation_invalid(self):
        with self.assertRaises(ValueError):
            Book("", "Title", "Author")
        with self.assertRaises(ValueError):
            Book("123", "", "Author")
        with self.assertRaises(ValueError):
            Book("123", "Title", "")
        with self.assertRaises(ValueError):
            Book("123", "Title", "Author", 0)

    def test_issue_and_return_copy(self):
        book = Book("12345", "Test Title", "Test Author", 1)
        self.assertTrue(book.is_available())
        
        # Issue
        self.assertTrue(book.issue_copy())
        self.assertFalse(book.is_available())
        self.assertEqual(book.available_copies, 0)
        
        # Issue when none available
        self.assertFalse(book.issue_copy())
        
        # Return
        self.assertTrue(book.return_copy())
        self.assertTrue(book.is_available())
        self.assertEqual(book.available_copies, 1)
        
        # Return when full
        self.assertFalse(book.return_copy())


class TestLibraryManager(unittest.TestCase):

    def setUp(self):
        self.test_storage = "test_library_data.json"
        self.manager = LibraryManager(storage_file=self.test_storage)

    def tearDown(self):
        if os.path.exists(self.test_storage):
            os.remove(self.test_storage)

    def test_add_book_new(self):
        book = self.manager.add_book("978-0132350884", "Clean Code", "Robert C. Martin", 2)
        self.assertEqual(len(self.manager.get_all_books()), 1)
        self.assertEqual(book.total_copies, 2)
        self.assertEqual(book.available_copies, 2)

    def test_add_book_existing_updates_copies(self):
        self.manager.add_book("111", "Book A", "Author A", 2)
        self.manager.add_book("111", "Book A", "Author A", 3)
        book = self.manager.books["111"]
        self.assertEqual(book.total_copies, 5)
        self.assertEqual(book.available_copies, 5)

    def test_search_books(self):
        self.manager.add_book("101", "Python 101", "Alice Smith", 1)
        self.manager.add_book("102", "Advanced Python", "Bob Jones", 1)
        self.manager.add_book("103", "Java Basics", "Alice Smith", 1)

        # Search by title
        results = self.manager.search_books("Python")
        self.assertEqual(len(results), 2)

        # Search by author
        results = self.manager.search_books("Alice Smith")
        self.assertEqual(len(results), 2)

        # Search by ISBN
        results = self.manager.search_books("103")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].title, "Java Basics")

        # Search non-existent
        results = self.manager.search_books("Ruby")
        self.assertEqual(len(results), 0)

    def test_issue_and_return_flow(self):
        self.manager.add_book("202", "Design Patterns", "Gang of Four", 1)
        
        # Issue book
        self.assertTrue(self.manager.issue_book("202"))
        self.assertEqual(self.manager.books["202"].available_copies, 0)
        
        # Issue again (should fail)
        self.assertFalse(self.manager.issue_book("202"))
        
        # Return book
        self.assertTrue(self.manager.return_book("202"))
        self.assertEqual(self.manager.books["202"].available_copies, 1)

    def test_issue_return_nonexistent_book(self):
        with self.assertRaises(KeyError):
            self.manager.issue_book("999")
        with self.assertRaises(KeyError):
            self.manager.return_book("999")


if __name__ == "__main__":
    unittest.main()
