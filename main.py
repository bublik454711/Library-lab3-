class Library:
    def __init__(self):
        self._books = []
    def add_book(self, title, author):
        book = {"title": title, "author": author, "is_borrowed": False}
        self._books.append(book)
        return True

    def get_books_count(self):
        return len(self._books)

    def find_by_title(self, title):
        for book in self._books:
            if book["title"] == title:
                return book
        return None

    def borrow_book(self, title):
        book = self.find_by_title(title)
        if book and not book["is_borrowed"]:
            book["is_borrowed"] = True
            return True
        return False

    def return_book(self, title):
        book = self.find_by_title(title)
        if book and book["is_borrowed"]:
            book["is_borrowed"] = False
            return True
        return False

    def get_all_books(self):
        return self._books

def main():
    lib = Library()

    while True:
        print("\nСИСТЕМА УПРАВЛЕНИЯ БИБЛИОТЕКОЙ")
        print("1. Добавить книгу")
        print("2. Найти книгу по названию")
        print("3. Выдать книгу")
        print("4. Вернуть книгу")
        print("5. Показать все книги")
        print("0. Выход")

        choice = input("Ваш выбор: ")

        if choice == "0":
            break
        elif choice == "1":
            title = input("Название: ")
            author = input("Автор: ")
            lib.add_book(title, author)
            print(f"Книга '{title}' добавлена!")
        elif choice == "2":
            title = input("Название для поиска: ")
            book = lib.find_by_title(title)
            if book:
                if book["is_borrowed"]:
                    status = "выдана"
                else:
                    status ="в наличии"
                print(f"Найдено: {book['title']} - {book['author']} ({status})")
            else:
                print("Книга не найдена")
        elif choice == "3":
            title = input("Название книги для выдачи: ")
            if lib.borrow_book(title):
                print(f"Книга '{title}' выдана")
            else:
                print("Не удалось выдать книгу (не найдена или уже выдана)")
        elif choice == "4":
            title = input("Название книги для возврата: ")
            if lib.return_book(title):
                print(f"Книга '{title}' возвращена")
            else:
                print("Не удалось вернуть книгу")
        elif choice == "5":
            books = lib.get_all_books()
            if not books:
                print("Библиотека пуста")
            else:
                print("\nВСЕ КНИГИ")
                for i, book in enumerate(books, 1):
                    if book["is_borrowed"]:
                        status = "выдана"
                    else:
                        status = "в наличии"
                    print(f"{i}. {book['title']} - {book['author']} [{status}]")
        else:
            print("Неверный выбор")


if __name__ == "__main__":
    main()
