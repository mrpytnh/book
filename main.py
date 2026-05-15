import json
import os

FILENAME = 'books.json'


def load_books():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_books(books):
    with open(FILENAME, 'w', encoding='utf-8') as f:
        json.dump(books, f, ensure_ascii=False, indent=4)


def add_book(books):
    author = input("Автор: ")
    title = input("Название: ")

    # Проверка на дубликаты (для Issue)
    for book in books:
        if book['author'] == author and book['title'] == title:
            print("Ошибка: Такая книга уже есть!")
            return

    try:
        score = int(input("Оценка (1-5): "))
        if not (1 <= score <= 5):
            raise ValueError
    except ValueError:
        print("Ошибка: Оценка должна быть числом от 1 до 5")
        return

    date = input("Дата прочтения: ")
    books.append({
        "author": author,
        "title": title,
        "score": score,
        "date": date
    })
    save_books(books)
    print("Книга добавлена!")


def show_all_books(books):
    if not books:
        print("Список пуст.")
        return
    for i, book in enumerate(books, 1):
        print(f"{i}. {book['author']} — «{book['title']}» ({book['score']}/5)")


def show_stats(books):
    if not books:
        print("Нет данных для статистики.")
        return

    avg_score = sum(b['score'] for b in books) / len(books)
    print(f"Средняя оценка: {avg_score:.2f}")

    authors = {}
    for b in books:
        authors[b['author']] = authors.get(b['author'], 0) + 1

    print("Статистика по авторам:")
    for author, count in authors.items():
        print(f" - {author}: {count} кн.")


def delete_book(books):
    show_all_books(books)
    try:
        idx = int(input("Введите номер книги для удаления: ")) - 1
        if 0 <= idx < len(books):
            removed = books.pop(idx)
            save_books(books)
            print(f"Удалена книга: {removed['title']}")
        else:
            print("Неверный номер.")
    except ValueError:
        print("Введите число.")


def search_book(books):
    query = input("Введите автора или название для поиска: ").lower()
    results = [b for b in books if query in b['author'].lower() or query in b['title'].lower()]

    if not results:
        print("Ничего не найдено.")
        return

    for i, book in enumerate(results, 1):
        print(f"{i}. {book['author']} — «{book['title']}» ({book['score']}/5)")


def main():
    while True:
        books = load_books()
        print("\n--- ТРЕКЕР КНИГ ---")
        print("1. Добавить\n2. Показать все\n3. Статистика\n4. Удалить\n5. Поиск\n6. Выход")
        choice = input("Выберите действие: ")

        if choice == '1':
            add_book(books)
        elif choice == '2':
            show_all_books(books)
        elif choice == '3':
            show_stats(books)
        elif choice == '4':
            delete_book(books)
        elif choice == '5':
            search_book(books)
        elif choice == '6':
            break


if __name__ == "__main__":
    main()



