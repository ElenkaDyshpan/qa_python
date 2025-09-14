import pytest
from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_genre, который нам возвращает метод get_books_genre, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

    def test_init_favorites_len_is_zero(self):
        collector = BooksCollector()

        assert len(collector.favorites) == 0

    @pytest.mark.parametrize('genre', ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии'])
    def test_init_all_genre_exist(self, genre):
        collector = BooksCollector()
        assert genre in collector.genre

    def test_add_new_book_add_book_one_more_time_not_possible(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем книгу
        collector.add_new_book('Гордость и предубеждение и зомби')
        # добавляем эту же книгу повторно
        collector.add_new_book('Гордость и предубеждение и зомби')

        # проверяем, что книга не добавилась второй раз
        # словарь books_genre, который нам возвращает метод get_books_genre, имеет длину 1
        assert len(collector.get_books_genre()) == 1

    # проверяем добавление книги, если длина названия книги в диапозоне 1-40
    @pytest.mark.parametrize('name', ['Я', 'Мы', 'Гордость и предубеждение', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'])
    def test_add_new_book_name_more_then0_and_less_then41_true(self, name):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем книгу в словарь books_genre
        collector.add_new_book(name)

        # проверяем добавилась ли книга в словарь books_genre
        assert len(collector.get_books_genre()) == 1

    # проверяем, что книга не добавляется, если длина названия больше 40 символов
    @pytest.mark.parametrize('name', ['aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaи еще немного символов'])
    def test_add_new_book_name_more_then40_false(self, name):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем книгу в словарь books_genre
        collector.add_new_book(name)

        # проверяем, что книга не добавилась в словарь books_genre
        assert len(collector.get_books_genre()) == 0

    # проверяем, что жанр устанавливается книге
    def test_set_book_genre_true(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector ()

        # создаем переменные с названием книги и жанром
        book_name = 'Властелин колец'
        genre = 'Фантастика'

        # добавляем книгу в словарь books_genre
        collector.add_new_book(book_name)

        # устанавливаем жанр к книге
        collector.set_book_genre(book_name,genre)
        
        # проверяем, что нужный жанр установлен к книге
        assert collector.get_book_genre(book_name) == genre 
        
    # проверяем, что жанр, которого нет в списке, не устанавливается
    def test_set_book_genre_genre_is_not_exist_in_genre_list_false(self):
       
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector ()
        
        #создаем переменные с названием книги и жанра, которого нет в списке
        genre = 'Аниме'
        book_name = 'Селойрмун'
        
        # добавляем книгу в словарь books_genre
        collector.add_new_book(book_name) 

        # устанавливаем жанр к книге
        collector.set_book_genre(book_name, genre)
        
        # проверяем, что жанр, которого нет в списке, не установился и остался пустым
        assert collector.get_book_genre(book_name) == ''

    # проверяем, что по имени книги получаем жанр
    def test_get_book_genre_true(self):   
        # создаем экземпляр (объект) класса BooksCollector  
        collector = BooksCollector ()

        #  добавляем книгу в словарь books_genre
        collector.add_new_book('Властелин колец')

        #  устанавливаем книге жанр
        collector.set_book_genre('Властелин колец', 'Фантастика')

        # проверяем, что метод get_book_genre возвращает жанр книги
        assert collector.get_book_genre('Властелин колец') != None

    # проверяем, что мы можем получить список книг с определенным жанром
    def test_get_books_with_specific_genre_true(self):
        # создаем экземпляр (объект) класса BooksCollector  
        collector = BooksCollector ()

        # создаем переменную со списом книг и переменную с жанром
        books_list = ['Братство кольца', 'Две крепости', 'Возвращение короля']
        genre = 'Фантастика'

        # добавляем книги из списка в словарь books_genre и устанавливаем им жанр
        for book in books_list:
            collector.add_new_book(book)
            collector.set_book_genre(book, genre)

        # проверяем, что при список получаемый по жанру в переменной genre соответтствует списку books_list
        assert collector.get_books_with_specific_genre(genre) == books_list

    # проверяем, что метод get_books_genre возвращает список books_genre
    def test_get_books_genre_return_all_books_with_genres(self):
        # создаем экземпляр (объект) класса BooksCollector  
        collector = BooksCollector ()

        # объявляем переменные books_list и genres_list со списками книг и жанров

        books_list = ['Братство кольца', 'Две крепости', 'Возвращение короля']
        genres_list = ['Фантастика', 'Ужасы', 'Детективы']

        # добавляем книги из списка в словарь books_genre и устанавливаем им жанр
        for index, book in enumerate(books_list):
            collector.add_new_book(book)
            collector.set_book_genre(book, genres_list[index])

        # получаем словарь books_genre
        books_genre = collector.get_books_genre()

        # проверяем что books_genre содержит все книги с их жанрами
        assert len(books_genre) == len(books_list)
        
        for index, book in enumerate(books_list):
            assert book in books_genre and books_genre[book] == genres_list[index]

    # проверяем, что метод get_books_for_children возвращает все книги подходящие детям
    def test_get_books_for_children_return_all_books_for_children(self):
        # создаем экземпляр (объект) класса BooksCollector  
        collector = BooksCollector ()

        # добавляем книгу для взрослях и устанавливаем ей жанр из списка genre_age_rating
        adult_book = 'Книга для взрослых'
        adult_genre = 'Ужасы'

        collector.add_new_book(adult_book)
        collector.set_book_genre(adult_book, adult_genre)

        # добавляем книгу для детей и устанавливаем ей жанр не входящий в список genre_age_rating
        children_book = 'Книга для детей'
        children_genre = 'Фантастика'

        collector.add_new_book(children_book)
        collector.set_book_genre(children_book, children_genre)

        # проверяем, что метод get_books_for_children возвращает только книги подходящие детям
        child_books_list = collector.get_books_for_children()

        assert len(child_books_list) == 1 and children_book in child_books_list

    # проверяем, что книгу можно добавить в избранное
    def test_add_books_in_favorite_true(self):
        # создаем экземпляр (объект) класса BooksCollector  
        collector = BooksCollector ()

        # создаем переменную с названием книги
        book_name = 'Властелин колец'

        #  добавляем книгу в словарь books_genre
        collector.add_new_book(book_name)

        # добавляем книгу в избранное
        collector.add_book_in_favorites(book_name)

        # проворяем, что книга добавилась в избранное
        # список favorites, который нам возвращает метод get_list_of_favorites_books имеет длинну 1
        assert len(collector.get_list_of_favorites_books()) == 1

    # проверяем, что книга удаляется из избранного
    def test_delete_book_from_favorites_true(self):
        # создаем экземпляр (объект) класса BooksCollector  
        collector = BooksCollector ()

        # добавляем 3 книги в избранное
        books_list = ['Братство кольца', 'Две крепости', 'Возвращение короля']
        for book in books_list:
            collector.add_new_book(book)
            collector.add_book_in_favorites(book)

        # удаляем одну книгу из избранного
        collector.delete_book_from_favorites('Возвращение короля')

        # проверяем, что в избранном только 2 книги 
        # список favorites, который нам возвращает метод get_list_of_favorites_books имеет длинну 2
        assert len(collector.get_list_of_favorites_books()) == 2

    # проверяем, что метод get_list_of_favorites_books возвращает список избранных книг
    def test_get_list_of_favorites_books_return_list_of_favorite_books(self):
        # создаем экземпляр (объект) класса BooksCollector  
        collector = BooksCollector ()

        # создаем переменную с названием книги
        book_name = 'Властелин колец'

        #  добавляем книгу в словарь books_genre
        collector.add_new_book(book_name)

        # добавляем книгу в избранное
        collector.add_book_in_favorites(book_name)

        # проверяем, что метод get_list_of_favorites_books возвращает список ибранных книг
        assert book_name in collector.get_list_of_favorites_books()


