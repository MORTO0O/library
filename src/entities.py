class LibraryItem:
    def __init__(self, title: str, author: str, year: int):
        self.title = title
        self.author = author
        self.year = year

    def __repr__(self):
        return f"Item: {self.title}, Author: {self.author}, Year: {self.year}"

class Book(LibraryItem):
    def __init__(self, title: str, author: str, year: int, genre: str, isbn):
        super().__init__(title, author, year)
        self.genre = genre
        self.isbn = isbn
    def __repr__(self):
        return f"Book: {self.title} by {self.author}, [{self.isbn}]"

class Magazine(LibraryItem):
    def __init__(self, title, author, year, issue_number):
        super().__init__(title, author, year)
        self.issue_number = issue_number
