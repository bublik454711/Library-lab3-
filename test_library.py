import pytest
from main import Library

def test_library_creation():
    #Тест на создание экземпляра класса Library
    library = Library()
    assert library is not None

def test_add_book_single():
    #Тест на добавление одной книги
    library = Library()
    result = library.add_book("Ревизор", "Николай Гоголь")
    assert result is True
    assert library.get_books_count() == 1

def test_add_book_two_different():
    #Тест на добавление двух разных книг
    library = Library()
    library.add_book("Война и мир", "Толстой")
    library.add_book("Преступление и наказание", "Достоевский")
    assert library.get_books_count() == 2


def test_find_book_by_title_exists():
    #Поиск книги, которая есть в библиотеке
    library = Library()
    library.add_book("Война и мир", "Толстой")
    library.add_book("Преступление и наказание", "Достоевский")

    found = library.find_by_title("Война и мир")
    assert found is not None
    assert found["title"] == "Война и мир"
    assert found["author"] == "Толстой"


def test_find_book_by_title_another():
    #Поиск другой книги
    library = Library()
    library.add_book("Война и мир", "Толстой")
    library.add_book("Преступление и наказание", "Достоевский")

    found = library.find_by_title("Преступление и наказание")
    assert found is not None
    assert found["title"] == "Преступление и наказание"
    assert found["author"] == "Достоевский"


def test_borrow_book_success():
    #Успешная выдача книги
    library = Library()
    library.add_book("Ревизор", "Николай Гоголь")

    result = library.borrow_book("Ревизор")
    assert result is True

    book = library.find_by_title("Ревизор")
    assert book["is_borrowed"] is True


def test_return_book():
    #Возврат книги
    library = Library()
    library.add_book("Ревизор", "Николай Гоголь")
    library.borrow_book("Ревизор")

    result = library.return_book("Ревизор")
    assert result is True

    book = library.find_by_title("Ревизор")
    assert book["is_borrowed"] is False

def test_get_all_books():
    # Возврат всех книг
    library = Library()
    library.add_book("Война и мир", "Толстой")
    library.add_book("Преступление и наказание", "Достоевский")

    books = library.get_all_books()

    assert len(books) == 2
    assert books[0]["title"] == "Война и мир"
    assert books[0]["author"] == "Толстой"
    assert books[1]["title"] == "Преступление и наказание"
    assert books[1]["author"] == "Достоевский"