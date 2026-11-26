def add_book(books):
    title = input("Введите название книги: ").strip()
    if title == "":
        print("Ошибка: название книги не может быть пустым.")
    else:
        books.append(title)
        print("Книга добавлена!")


def show_all_books(books):
    if len(books) == 0:
        print("Дневник пуст")
        return

    for i in range(len(books)):
        print(f"{i + 1}. {books[i]}")


def show_last_five(books):
    if len(books) == 0:
        print("Дневник пуст")
        return

    last_books = books[-5:]
    for book in last_books:
        print(book)


def replace_book(books):
    if len(books) == 0:
        print("Дневник пуст")
        return

    num_str = input("Введите номер книги для замены: ").strip()
    
    if not num_str.isdigit():
        print("Ошибка: нужно ввести положительное число.")
        return

    num = int(num_str)
    if num < 1 or num > len(books):
        print("Ошибка: книги с таким номером нет.")
        return

    new_title = input("Введите новое название книги: ").strip()
    if new_title == "":
        print("Ошибка: название книги не может быть пустым.")
        return

    books[num] = new_title
    print("Название обновлено!")


def search_book(books):
    if len(books) == 0:
        print("Дневник пуст")
        return

    query = input("Введите слово для поиска: ").strip().lower()
    if query == "":
        print("Ошибка: пустой поисковый запрос.")
        return

    found = False
    for i in range(len(books)):
        if query in books[i]:
            print(f"{i + 1}. {books[i]}")
            found = True

    if not found:
        print("Ничего не найдено")


def show_stats(books):
    if len(books) == 0:
        print("Дневник пуст")
        return

    print("Всего прочитано книг:", len(books))
    print("Первая книга:", books)
    print("Последняя книга:", books[-1])


def main():
    books = []

    while True:
        print("\n=== ЧИТАТЕЛЬСКИЙ ДНЕВНИК ===")
        print("1 — Добавить книгу")
        print("2 — Показать все книги")
        print("3 — Показать последние 5 прочитанных")
        print("4 — Заменить название по номеру")
        print("5 — Поиск по названию")
        print("6 — Статистика")
        print("0 — Выход")

        choice = input("Выберите пункт меню: ").strip()

        if choice == "1":
            add_book(books)
        elif choice == "2":
            show_all_books(books)
        elif choice == "3":
            show_last_five(books)
        elif choice == "4":
            replace_book(books)
        elif choice == "5":
            search_book(books)
        elif choice == "6":
            show_stats(books)
        elif choice == "0":
            print("До свидания! Приятного чтения!")
            break
        else:
            print("Ошибка: такого пункта меню нет.")
