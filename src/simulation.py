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
    isbn = f"{random.randint(100, 999)}-{random.randint(10, 99)}"
    return Book(t, a, y, g, isbn)


def run_simulation(steps=20, seed=None):
    if seed:
        random.seed(seed)
    lib = Library()

    print("=== Инициализация ===")
    for _ in range(3):
        lib.add_book(create_random_book())

    print(f"\n=== Старт ({steps} шагов) ===")

    for i in range(1, steps + 1):
        action = random.choice(['add', 'remove', 'find_auth', 'check_isbn', 'meteor'])
        print(f"\nШаг {i}: {action.upper()}")

        if action == 'add':
            b = create_random_book()
            lib.add_book(b)
            print(f" -> New: {b.title}")

        elif action == 'remove':
            if len(lib.books) > 0:
                target = lib.books[random.randint(0, len(lib.books) - 1)]
                lib.remove_book(target)
                print(f" -> Deleted: {target.title}")

        elif action == 'find_auth':
            auth = random.choice(AUTHORS)
            print(f" -> Search {auth}: {len(lib.find_by_author(auth))} found")

        elif action == 'check_isbn':
            print(" -> ISBN check...")

        elif action == 'meteor':
            count = len(lib.books)
            if count > 0:
                # Генерируем случайные границы среза
                start = random.randint(0, count - 1)
                end = random.randint(start, count)

                # Использование __getitem__ со слайсом
                destroyed = lib.books[start:end]

                print(f" -> Метеорит ударил по секции [{start}:{end}]")
                print(f" -> Уничтожено книг: {len(destroyed)}")

                # Удаляем из копии списка, чтобы не сломать итерацию
                for book in destroyed:
                    lib.remove_book(book)
            else:
                print(" -> Метеорит упал в пустую библиотеку.")

    print("\n=== Конец ===")
    print(f"Книг: {len(lib.books)}")