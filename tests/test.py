import unittest
from src.entities import Book
from src.library import Library


class TestSimpleLibrary(unittest.TestCase):

    def setUp(self):
        self.book1 = Book("Test1", "Ivanov", 2020, "Test", "111")
        self.book2 = Book("Test2", "Petrov", 2021, "Test", "222")
        self.book3 = Book("Test3", "Sidorov", 2022, "Test", "333")
        self.lib = Library()

    def test_add_and_len(self):
        self.lib.add_book(self.book1)
        self.assertEqual(len(self.lib.books), 1)

    def test_search_by_author(self):
        self.lib.add_book(self.book1)
        results = self.lib.find_by_author("Ivanov")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].title, "Test1")

    def test_remove(self):
        self.lib.add_book(self.book1)
        self.lib.remove_book(self.book1)
        self.assertEqual(len(self.lib.books), 0)

    def test_getitem_index(self):
        """Тест доступа по индексу [i]."""
        self.lib.add_book(self.book1)
        self.lib.add_book(self.book2)

        # Проверяем прямой доступ
        self.assertEqual(self.lib.books[0], self.book1)
        self.assertEqual(self.lib.books[1], self.book2)
        # Проверяем отрицательный индекс
        self.assertEqual(self.lib.books[-1], self.book2)

    def test_getitem_slice(self):
        """Тест доступа по срезу [start:end]."""
        self.lib.add_book(self.book1)
        self.lib.add_book(self.book2)
        self.lib.add_book(self.book3)

        # Берем срез первых двух книг
        slice_res = self.lib.books[0:2]

        # Проверяем, что вернулся список
        self.assertIsInstance(slice_res, list)
        self.assertEqual(len(slice_res), 2)
        self.assertEqual(slice_res[0], self.book1)
        self.assertEqual(slice_res[1], self.book2)

        # Проверяем срез с шагом [::2]
        step_slice = self.lib.books[::2]
        self.assertEqual(len(step_slice), 2)
        self.assertEqual(step_slice[0], self.book1)
        self.assertEqual(step_slice[1], self.book3)


if __name__ == '__main__':
    unittest.main()