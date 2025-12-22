from .my_collections import BookCollection, IndexDict

class Library:
    def __init__(self):
        self.books = BookCollection()   # Список всех книг
        self.indices = IndexDict()      # Быстрый поиск

    def add_book(self, book):
        self.books.add(book)
        self.indices.add_book(book)

    def remove_book(self, book):
        self.books.remove(book)
        self.indices.remove_book(book)

    def find_by_author(self, author):
        return self.indices.search_author(author)

    def find_by_isbn(self, isbn):
        return self.indices.search_isbn(isbn)