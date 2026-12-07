
FILE = "books.txt"


# Загрузка данных
def load():
    books = []
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            for line in f:
                d = line.strip().split("|")
                if len(d) == 6:
                    books.append({
                        "id": int(d[0]), "title": d[1],
                        "author": d[2], "year": int(d[3]),
                        "total": int(d[4]), "issued": int(d[5])
                    })
    except FileNotFoundError:
        pass
    return books


# Сохранение данных
def save(books):
    with open(FILE, "w", encoding="utf-8") as f:
        for b in books:
            f.write(f"{b['id']}|{b['title']}|{b['author']}|"
                    f"{b['year']}|{b['total']}|{b['issued']}\n")


# Поиск книги по ID
def find(books, id):
    for b in books:
        if b["id"] == id:
            return b
    return None


# Вывод книги
def show(b):
    print(f"\nID: {b['id']} | {b['title']}")
    print(f"Автор: {b['author']} | Год: {b['year']}")
    print(f"Всего: {b['total']} | Выдано: {b['issued']}")
    print(f"Свободно: {b['total'] - b['issued']}")


# Показать все книги
def show_all(books):
    if not books:
        print("Каталог пуст.")
    for b in books:
        show(b)


# Добавление книги
def add(books):
    try:
        title = input("Название: ").strip()
        author = input("Автор: ").strip()
        year = int(input("Год: "))
        total = int(input("Количество: "))

        if not title or not author or year <= 0 or total <= 0:
            print("Некорректные данные!")
            return

        books.append({
            "id": max([b["id"] for b in books], default=0) + 1,
            "title": title, "author": author,
            "year": year, "total": total, "issued": 0
        })
        save(books)
        print("Книга добавлена.")
    except ValueError:
        print("Ошибка ввода!")


# Поиск по названию или автору
def search(books):
    s = input("Введите фрагмент: ").lower()
    result = [b for b in books
              if s in b["title"].lower() or s in b["author"].lower()]

    if result:
        for b in result:
            show(b)
    else:
        print("Ничего не найдено.")


# Изменение книги
def edit(books):
    try:
        b = find(books, int(input("ID книги: ")))
        if not b:
            print("Книга не найдена.")
            return

        for key, name in [("title", "Название"), ("author", "Автор")]:
            value = input(f"{name} ({b[key]}): ").strip()
            if value:
                b[key] = value

        for key, name in [("year", "Год"), ("total", "Количество")]:
            value = input(f"{name} ({b[key]}): ").strip()
            if value:
                value = int(value)
                if value <= 0 or (key == "total" and value < b["issued"]):
                    print("Некорректное значение!")
                    return
                b[key] = value

        save(books)
        print("Книга изменена.")
    except ValueError:
        print("Ошибка ввода!")


# Удаление книги
def delete(books):
    try:
        b = find(books, int(input("ID книги: ")))
        if not b:
            print("Книга не найдена.")
        elif b["issued"]:
            print("Нельзя удалить: есть выданные экземпляры.")
        else:
            books.remove(b)
            save(books)
            print("Книга удалена.")
    except ValueError:
        print("Ошибка ввода!")


# Выдача и возврат экземпляров
def circulation(books, operation):
    try:
        b = find(books, int(input("ID книги: ")))
        if not b:
            print("Книга не найдена.")
            return

        count = int(input("Количество: "))
        if count <= 0:
            print("Количество должно быть положительным.")
            return

        if operation == "issue":
            if count > b["total"] - b["issued"]:
                print("Недостаточно свободных экземпляров.")
                return
            b["issued"] += count
        else:
            if count > b["issued"]:
                print("Нельзя вернуть больше выданного.")
                return
            b["issued"] -= count

        save(books)
        print("Операция выполнена.")
    except ValueError:
        print("Ошибка ввода!")


# Статистика
def stats(books):
    total = sum(b["total"] for b in books)
    issued = sum(b["issued"] for b in books)

    print("\nНаименований:", len(books))
    print("Всего экземпляров:", total)
    print("Выдано:", issued)
    print("Свободно:", total - issued)


# Главное меню
def main():
    books = load()

    while True:
        print("""
========= БИБЛИОТЕКА =========
1. Показать все книги
2. Добавить книгу
3. Найти книгу
4. Изменить книгу
5. Удалить книгу
6. Выдать экземпляры
7. Принять возврат
8. Статистика
0. Выход
==============================
""")
        choice = input("Выберите действие: ")

        if choice == "1":
            show_all(books)
        elif choice == "2":
            add(books)
        elif choice == "3":
            search(books)
        elif choice == "4":
            edit(books)
        elif choice == "5":
            delete(books)
        elif choice == "6":
            circulation(books, "issue")
        elif choice == "7":
            circulation(books, "return")
        elif choice == "8":
            stats(books)
        elif choice == "0":
            save(books)
            print("Данные сохранены. До свидания!")
            break
        else:
            print("Неверный пункт меню!")


main()
