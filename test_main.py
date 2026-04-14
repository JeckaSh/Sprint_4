from main import BooksCollector

class TestBooksCollector:

    # ПЕРЕПИСАТЬ ТЕСТЫ С ПАРАМЕТРИЗАЦИЕЙ

    # Добавлние двух книг
    def test_add_new_book_add_two_books(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        assert len(collector.get_books_genre()) == 2

    # Устанавливаем жанр книги
    def test_set_book_genre_set_scary_genre(self):
        pass

    # Получаем жанр книги по её названию
    def test_get_book_genre_get_scary_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        collector.set_book_genre('Гордость и предубеждение и зомби', 'Ужасы')

        assert collector.get_book_genre('Гордость и предубеждение и зомби') == 'Ужасы'

    # Получение списка книг по жанру
    def test_get_books_with_specific_genre_get_scary_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        collector.set_book_genre('Гордость и предубеждение и зомби', 'Ужасы')

        scary_list = ['Гордость и предубеждение и зомби']

        assert collector.get_books_with_specific_genre('Ужасы') == scary_list

    # Получение словаря books_genre
    def test_get_books_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        collector.set_book_genre('Гордость и предубеждение и зомби', 'Ужасы')
        collector.set_book_genre('Что делать, если ваш кот хочет вас убить', 'Ужасы')

        books_genre = {'Гордость и предубеждение и зомби': 'Ужасы', 'Что делать, если ваш кот хочет вас убить': 'Ужасы'}

        assert collector.get_books_genre() == books_genre

    # Получение списка книг для детей позитивный
    def test_get_books_for_children_positive(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        collector.add_new_book('Гарри Поттер и камень автоматизации')

        collector.set_book_genre('Гордость и предубеждение и зомби', 'Ужасы')
        collector.set_book_genre('Что делать, если ваш кот хочет вас убить', 'Детектив')
        collector.set_book_genre('Гарри Поттер и камень автоматизации', 'Фантастика')

        books_for_children = ['Гарри Поттер и камень автоматизации']

        assert collector.get_books_for_children() == books_for_children

    # Добавление книги в избранное
    def test_add_book_in_favorites_add_two_books(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        collector.add_book_in_favorites('Гордость и предубеждение и зомби')
        collector.add_book_in_favorites('Что делать, если ваш кот хочет вас убить')

        assert len(collector.get_list_of_favorites_books()) == 2

    # Получение списка избранных книг
    def test_get_list_of_favorites_books(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        collector.add_book_in_favorites('Гордость и предубеждение и зомби')
        collector.add_book_in_favorites('Что делать, если ваш кот хочет вас убить')

        favorite_books = ['Гордость и предубеждение и зомби', 'Что делать, если ваш кот хочет вас убить']

        assert collector.get_list_of_favorites_books() == favorite_books

    # Удаление книги из избранного
    def test_delete_book_from_favorites(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        collector.add_book_in_favorites('Гордость и предубеждение и зомби')
        collector.add_book_in_favorites('Что делать, если ваш кот хочет вас убить')

        collector.delete_book_from_favorites('Гордость и предубеждение и зомби')

        assert len(collector.get_list_of_favorites_books()) == 1