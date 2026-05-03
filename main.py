class Library:
    def __init__(self):
        self._books = []
    def add_book(self, title, author):
        book = {"title": title, "author": author, "is_borrowed": False}
        self._books.append(book)
        return True

    def get_books_count(self):
        return len(self._books)

if __name__ == '__main__':
    print("test")
