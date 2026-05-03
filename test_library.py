import pytest
from main import Library

def test_library_creation():
    #Тест на создание экземпляра класса Library
    library = Library()
    assert library is not None