import random
from .entities import Book
from .library import Library

TITLES = ["Война и мир", "1984", "Му-му", "Гарри Поттер", "Колобок"]
AUTHORS = ["Толстой", "Оруэлл", "Тургенев", "Роулинг", "Народ"]
GENRES = ["Роман", "Фантастика", "Драма", "Сказка"]


def create_random_book():
    t = random.choice(TITLES)
    a = random.choice(AUTHORS)
    y = random.randint(1900, 2024)
    g = random.choice(GENRES)
    # Генерируем случайный ISBN
    isbn = f"{random.randint(100, 999)}-{random.randint(10, 99)}"
    return Book(t, a, y, g, isbn)


def run_simulation(steps=20, seed=None):
    if seed:
        random.seed(seed)

    lib = Library()

    # 1. Начальное заполнение (3 книги)
    print("=== Инициализация ===")
    for _ in range(3):
        b = create_random_book()
        lib.add_book(b)
        print(f"Добавлена: {b}")

    print(f"\n=== Старт симуляции ({steps} шагов) ===")

    for i in range(1, steps + 1):
        # Выбираем случайное событие
        action = random.choice(['add', 'remove', 'find_auth', 'check_isbn'])
        print(f"\nШаг {i}: {action.upper()}")

        if action == 'add':
            new_book = create_random_book()
            lib.add_book(new_book)
            print(f" -> Пришла новая книга: {new_book.title}")

        elif action == 'remove':
            # Если книги есть, удаляем случайную
            if len(lib.books) > 0:
                # Берем случайный индекс
                idx = random.randint(0, len(lib.books) - 1)
                book_to_del = lib.books[idx]
                lib.remove_book(book_to_del)
                print(f" -> Списана книга: {book_to_del.title}")
            else:
                print(" -> Библиотека пуста, удалять нечего.")

        elif action == 'find_auth':
            # Ищем случайного автора
            target_author = random.choice(AUTHORS)
            found = lib.find_by_author(target_author)
            count = len(found)
            print(f" -> Поиск автора '{target_author}': найдено {count} шт.")

        elif action == 'check_isbn':
            # Проверяем ISBN (иногда существующий, иногда нет)
            if len(lib.books) > 0:
                rand_book = lib.books[random.randint(0, len(lib.books) - 1)]
                isbn_to_check = rand_book.isbn
            else:
                isbn_to_check = "000-00"

            result = lib.find_by_isbn(isbn_to_check)
            status = "ЕСТЬ В НАЛИЧИИ" if result else "НЕТ"
            print(f" -> Проверка по каталогу ISBN {isbn_to_check}: {status}")

    print("\n=== Конец симуляции ===")
    print(f"Всего книг: {len(lib.books)}")