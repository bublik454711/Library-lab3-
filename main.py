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


if __name__ == '__main__':
    print("test")
