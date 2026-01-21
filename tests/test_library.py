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

