from .my_collections import BookCollection, IndexDict

class Library:
    def __init__(self):
        self.books = BookCollection()
        self.indices = IndexDict()

    def add_book(self, item):
        self.books.add(item)
        self.indices.add_item(item)

    def remove_book(self, item):
        self.books.remove(item)
        self.indices.remove_item(item)

    def find_by_author(self, author):
        return self.indices.search_author(author)

    def find_by_isbn(self, isbn):
        return self.indices.search_isbn(isbn)