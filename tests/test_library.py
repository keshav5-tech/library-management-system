import unittest
from src.library import Library

class TestLibrarySprint1(unittest.TestCase):

    def setUp(self):
        self.lib = Library()

    def test_add_book_success(self):
        self.lib.add_book(1, "1984", "George Orwell")
        self.assertIn(1, self.lib.books)

    def test_duplicate_book_raises_error(self):
        self.lib.add_book(1, "1984", "George Orwell")
        with self.assertRaises(ValueError):
            self.lib.add_book(1, "Animal Farm", "George Orwell")

if __name__ == "__main__":
    unittest.main()
class TestLibrarySprint2(unittest.TestCase):

    def setUp(self):
        self.lib = Library()
        self.lib.add_book(1, "1984", "George Orwell")

    def test_borrow_available_book(self):
        self.lib.borrow_book(1)
        self.assertEqual(self.lib.books[1]["status"], "Borrowed")

    def test_borrow_unavailable_book_raises_error(self):
        self.lib.borrow_book(1)
        with self.assertRaises(ValueError):
            self.lib.borrow_book(1)

    def test_return_book_updates_status(self):
        self.lib.borrow_book(1)
        self.lib.return_book(1)
        self.assertEqual(self.lib.books[1]["status"], "Available")
        
class TestLibrarySprint3(unittest.TestCase):

    def test_report_contains_header_and_book(self):
        lib = Library()
        lib.add_book(1, "1984", "George Orwell")

        report = lib.generate_report()

        self.assertIn("ID | Title | Author | Status", report)
        self.assertIn("1984", report)


