class BookCollection:
    """Пользовательский список (композиция)."""
    def __init__(self):
        self.inner_list = []

    def add(self, item):
        self.inner_list.append(item)

    def remove(self, item):
        if item in self.inner_list:
            self.inner_list.remove(item)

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
        self.by_isbn = {}
        self.by_author = {}
        self.by_year = {}

    def add_item(self, item):
        # Индексируем ISBN только если он есть (для Книг)
        if hasattr(item, 'isbn'):
            self.by_isbn[item.isbn] = item

        # Индексируем по Автору
        if item.author not in self.by_author:
            self.by_author[item.author] = []
        self.by_author[item.author].append(item)

        # Индексируем по Году
        if item.year not in self.by_year:
            self.by_year[item.year] = []
        self.by_year[item.year].append(item)

    def remove_item(self, item):
        # Удаляем из ISBN
        if hasattr(item, 'isbn') and item.isbn in self.by_isbn:
            del self.by_isbn[item.isbn]

        # Удаляем из Автора
        if item.author in self.by_author:
            if item in self.by_author[item.author]:
                self.by_author[item.author].remove(item)

        # Удаляем из Года
        if item.year in self.by_year:
            if item in self.by_year[item.year]:
                self.by_year[item.year].remove(item)

    def search_author(self, author):
        return self.by_author.get(author, [])

    def search_isbn(self, isbn):
        return self.by_isbn.get(isbn)

    def __getitem__(self, key):
        if key in self.by_isbn:
            return self.by_isbn[key]
        raise KeyError(f"Книга с ISBN {key} не найдена")