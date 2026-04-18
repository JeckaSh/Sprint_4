import pytest

from main import BooksCollector


class TestBooksCollector:

    def test_add_new_book_add_one_book(self, collector):

        book = "Книга"
        collector.add_new_book(book)

        assert len(collector.get_books_genre()) == 1


    def test_add_new_book_add_dublicate(self):
        collector = BooksCollector()

        book = "Уникальная книга"
        collector.add_new_book(book)
        collector.add_new_book(book)

        assert len(collector.get_books_genre()) == 1


    @pytest.mark.parametrize(
        "book", ["", "Очень длинное название длинной в 40+ символов"]
    )
    def test_add_new_book_edge_cases(self, collector, book):

        collector.add_new_book(book)

        assert len(collector.get_books_genre()) == 0


    @pytest.mark.parametrize(
        "book, genre",
        [
            ("Книга 1", "Фантастика"),
            ("Книга 2", "Ужасы"),
            ("Книга 3", "Детективы"),
            ("Книга 4", "Мультфильмы"),
            ("Книга 5", "Комедии"),
        ],
    )
    def test_get_book_genre(self, collector, book, genre):

        collector.add_new_book(book)
        collector.set_book_genre(book, genre)

        assert collector.get_book_genre(book) == genre


    @pytest.mark.parametrize("genre, expected_books", [
        ("Ужасы", ["Книга ужасов 1", "Книга ужасов 2"]),
        ("Фантастика", ["Фантастическая книга"]),
        ("Комедии", []),
    ])
    def test_get_books_with_specific_genre(self, collector_with_books, genre, expected_books):

        result = collector_with_books.get_books_with_specific_genre(genre)
        
        assert result == expected_books


    def test_set_book_genre_invalid_genre(self, collector):

        book = 'Книга'
        genre = 'Неизвестный жанр'

        collector.add_new_book(book)
        collector.set_book_genre(book, genre)

        assert collector.get_book_genre(book) == ''


    def test_get_books_genre(self, collector):

        books = {
            "Книга 1": "Фантастика",
            "Книга 2": "Ужасы",
            "Книга 3": "Детективы",
            "Книга 4": "Мультфильмы",
            "Книга 5": "Комедии"
        }

        for key, value in books.items():
            collector.add_new_book(key)
            collector.set_book_genre(key, value)

        assert collector.get_books_genre() == books


    def test_get_books_for_children_positive(self, collector):

        books = {
            "Книга 1": "Фантастика",
            "Книга 2": "Ужасы",
            "Книга 3": "Детективы",
            "Книга 4": "Мультфильмы",
            "Книга 5": "Комедии"
        }

        expected_result = ['Книга 1', 'Книга 4', 'Книга 5']

        for key, value in books.items():
            collector.add_new_book(key)
            collector.set_book_genre(key, value)  

        result = collector.get_books_for_children()

        assert result == expected_result


    def test_add_book_in_favorites_add_two_books(self, collector):

        collector.add_new_book("Книга 1")
        collector.add_new_book("Книга 2")

        collector.add_book_in_favorites("Книга 1")
        collector.add_book_in_favorites("Книга 2")

        assert len(collector.get_list_of_favorites_books()) == 2


    def test_add_book_in_favorites_add_dublicate(self, collector):

        collector.add_new_book("Книга 1")

        collector.add_book_in_favorites("Книга 1")
        collector.add_book_in_favorites("Книга 1")

        assert len(collector.get_list_of_favorites_books()) == 1

    
    def test_get_list_of_favorites_books(self, collector):

        collector.add_new_book("Книга 1")
        collector.add_new_book("Книга 2")

        collector.add_book_in_favorites("Книга 1")
        collector.add_book_in_favorites("Книга 2")

        favorite_books = [
            "Книга 1",
            "Книга 2",
        ]

        assert collector.get_list_of_favorites_books() == favorite_books


    def test_delete_book_from_favorites(self, collector):

        collector.add_new_book("Книга 1")
        collector.add_new_book("Книга 2")

        collector.add_book_in_favorites("Книга 1")
        collector.add_book_in_favorites("Книга 2")

        collector.delete_book_from_favorites("Книга 1")

        assert len(collector.get_list_of_favorites_books()) == 1

    def test_delete_book_from_favorites_none_book(self, collector):

        collector.add_new_book("Книга 1")

        collector.add_book_in_favorites("Книга 1")

        collector.delete_book_from_favorites("Книга 2")

        assert len(collector.get_list_of_favorites_books()) == 1
