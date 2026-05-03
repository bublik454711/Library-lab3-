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