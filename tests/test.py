import unittest
from src.entities import Book
from src.library import Library


class TestSimpleLibrary(unittest.TestCase):

    def setUp(self):
        # Создаем тестовую книгу перед каждым тестом
        self.book1 = Book("Test1", "Ivanov", 2020, "Test", "111-11")
        self.lib = Library()

    def test_add_and_len(self):
        """Проверка добавления и подсчета длины."""
        self.lib.add_book(self.book1)
        # В коллекции должна быть 1 книга
        self.assertEqual(len(self.lib.books), 1)

    def test_search_by_author(self):
        """Проверка поиска по автору."""
        self.lib.add_book(self.book1)
        results = self.lib.find_by_author("Ivanov")
        # Должен вернуться список, где есть наша книга
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].title, "Test1")

    def test_remove(self):
        """Проверка удаления."""
        self.lib.add_book(self.book1)
        self.lib.remove_book(self.book1)
        # Должно стать 0
        self.assertEqual(len(self.lib.books), 0)
        # Поиск по автору тоже должен быть пуст
        self.assertEqual(len(self.lib.find_by_author("Ivanov")), 0)


if __name__ == '__main__':
    unittest.main()