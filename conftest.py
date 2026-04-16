import pytest

from main import BooksCollector

@pytest.fixture
def collector():
    collector = BooksCollector()

    return collector

@pytest.fixture
def collector_with_books():
    collector_with_books = BooksCollector()

    collector_with_books.add_new_book("Книга ужасов 1")
    collector_with_books.add_new_book("Книга ужасов 2")
    collector_with_books.add_new_book("Фантастическая книга")

    collector_with_books.set_book_genre("Книга ужасов 1", "Ужасы")
    collector_with_books.set_book_genre("Книга ужасов 2", "Ужасы")
    collector_with_books.set_book_genre("Фантастическая книга", "Фантастика")

    return collector_with_books