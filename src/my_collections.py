class BookCollection:
    """Пользовательский список (композиция)."""

    def __init__(self):
        self.inner_list = []

    def add(self, book):
        self.inner_list.append(book)

    def remove(self, book):
        if book in self.inner_list:
            self.inner_list.remove(book)

    # Магические методы, чтобы работало len(), for, []
    def __iter__(self):
        return iter(self.inner_list)

    def __len__(self):
        return len(self.inner_list)

    def __getitem__(self, index):
        return self.inner_list[index]

    def __contains__(self, item):
        return item in self.inner_list


class IndexDict:
    """Пользовательский словарь для индексов."""

    def __init__(self):
        # Три отдельных словаря для удобства
        self.by_isbn = {}  # Один к одному
        self.by_author = {}  # Один ко многим
        self.by_year = {}  # Один ко многим

    def add_book(self, book):
        # 1. Индекс по ISBN
        self.by_isbn[book.isbn] = book

        # 2. Индекс по Автору (создаем список, если автора нет)
        if book.author not in self.by_author:
            self.by_author[book.author] = []
        self.by_author[book.author].append(book)

        # 3. Индекс по Году
        if book.year not in self.by_year:
            self.by_year[book.year] = []
        self.by_year[book.year].append(book)

    def remove_book(self, book):
        # Удаляем из ISBN
        if book.isbn in self.by_isbn:
            del self.by_isbn[book.isbn]

        # Удаляем из Автора
        if book.author in self.by_author:
            books_list = self.by_author[book.author]
            if book in books_list:
                books_list.remove(book)

        # Удаляем из Года
        if book.year in self.by_year:
            books_list = self.by_year[book.year]
            if book in books_list:
                books_list.remove(book)

    # Методы поиска
    def search_isbn(self, isbn):
        return self.by_isbn.get(isbn)

    def search_author(self, author):
        return self.by_author.get(author, [])

    def search_year(self, year):
        return self.by_year.get(year, [])