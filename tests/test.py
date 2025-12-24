import unittest
from src.entities import Book, Magazine
from src.my_collections import BookCollection, IndexDict
from src.library import Library


class TestMagazineIntegration(unittest.TestCase):
    def setUp(self):
        self.lib = Library()
        self.book = Book("The Hobbit", "Tolkien", 1937, "Fantasy", "ISBN-HB")
        self.mag = Magazine("Time", "Time USA", 2023, 42)

    def test_mixed_collection_len(self):
        """Проверка, что коллекция принимает и книги, и журналы."""
        self.lib.add_book(self.book)
        self.lib.add_book(self.mag)
        self.assertEqual(len(self.lib.books), 2)

    def test_magazine_attributes(self):
        """Проверка специфичных полей журнала."""
        self.assertEqual(self.mag.issue_number, 42)
        self.assertEqual(self.mag.author, "Time USA")

    def test_search_integrity(self):
        """Проверка, что поиск по ISBN не ломается при наличии журналов."""
        self.lib.add_book(self.mag)
        self.lib.add_book(self.book)

        # Журнал не должен индексироваться по ISBN
        found_book = self.lib.find_by_isbn("ISBN-HB")
        self.assertEqual(found_book, self.book)

    def test_iteration_with_magazines(self):
        """Проверка, что итератор видит все типы объектов."""
        self.lib.add_book(self.book)
        self.lib.add_book(self.mag)
        types = [type(item) for item in self.lib.books]
        self.assertIn(Book, types)
        self.assertIn(Magazine, types)

    def test_magazine_repr(self):
        """Проверка строкового представления."""
        self.assertIn("Item: Time", str(self.mag))


if __name__ == '__main__':
    unittest.main()