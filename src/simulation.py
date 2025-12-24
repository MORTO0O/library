import random
from .entities import Book, Magazine
from .library import Library

TITLES = ["Война и мир", "1984", "Му-му", "Гарри Поттер", "Колобок"]
MAG_TITLES = ["Science Today", "National Geographic", "Vogue", "PC Gamer", "Nature"]
AUTHORS = ["Толстой", "Оруэлл", "Тургенев", "Роулинг", "Народ"]
GENRES = ["Роман", "Фантастика", "Драма", "Сказка"]


def create_random_item():
    """Создает случайный объект: Книгу или Журнал."""
    if random.random() > 0.3:  # 70% Книги
        return Book(
            title=random.choice(TITLES),
            author=random.choice(AUTHORS),
            year=random.randint(1900, 2024),
            genre=random.choice(GENRES),
            isbn=f"{random.randint(100, 999)}-{random.randint(10, 99)}"
        )
    else:  # 30% Журналы
        return Magazine(
            title=random.choice(MAG_TITLES),
            author="Редакция",
            year=random.randint(2020, 2025),
            issue_number=random.randint(1, 100)
        )


def run_simulation(steps=10, seed=None):
    if seed is not None:
        random.seed(seed)

    lib = Library()

    print("=== Инициализация библиотеки ===")
    for _ in range(5):
        item = create_random_item()
        lib.add_book(item)
        print(f"Добавлено: {item}")

    print(f"\n=== Старт симуляции ({steps} шагов) ===")

    for i in range(1, steps + 1):
        action = random.choice(['add', 'remove', 'find_auth', 'check_isbn', 'meteor'])
        print(f"\nШаг {i}: [{action.upper()}]")

        if action == 'add':
            item = create_random_item()
            lib.add_book(item)
            print(f" -> Поступил новый объект: {item}")

        elif action == 'remove':
            if len(lib.books) > 0:
                target = lib.books[random.randint(0, len(lib.books) - 1)]
                lib.remove_book(target)
                print(f" -> Объект удален: {target.title}")
            else:
                print(" -> Библиотека пуста")

        elif action == 'find_auth':
            auth = random.choice(AUTHORS + ["Редакция"])
            found = lib.find_by_author(auth)
            print(f" -> Поиск по автору '{auth}': найдено {len(found)}")

        elif action == 'check_isbn':
            # Ищем случайную книгу по ISBN из тех, что есть
            books_only = [b for b in lib.books if hasattr(b, 'isbn')]
            if books_only:
                target_isbn = random.choice(books_only).isbn
                found = lib.find_by_isbn(target_isbn)
                print(f" -> Поиск по ISBN {target_isbn}: {found.title if found else 'не найдено'}")
            else:
                print(" -> В библиотеке пока нет книг с ISBN")

        elif action == 'meteor':
            count = len(lib.books)
            if count > 1:
                start = random.randint(0, count - 1)
                end = random.randint(start, count)
                destroyed = lib.books[start:end]
                print(f" -> Метеорит уничтожил объекты в диапазоне {start}:{end} (всего {len(destroyed)} шт.)")
                for item in destroyed:
                    lib.remove_book(item)
            else:
                print(" -> Метеорит пролетел мимо")

    print("\n=== Конец симуляции ===")
    print(f"Элементов в библиотеке: {len(lib.books)}")