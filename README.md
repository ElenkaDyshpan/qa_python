# TestBooksCollector

Тестовый класс TestBooksCollector для тестирования класса BooksCollector содержит следующие тестовые методы:

## 1. test_add_new_book_add_two_books

Метод для тестирования метода add_new_book. Проверяет возможность добавления нескольких книг.

## 2. test_init_favorites_len_is_zero

Проверяет, что при создании объекта класса BooksCollector, он создается с полем favorites, содержащим пустой список.

## 3. test_init_all_genre_exist

Проверяет, что при создании объекта класса BooksCollector, он создается с полем genre, содержащим список со следующими жанрами: `'Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии'`. Принимает параметр genre - название жанраб наличие которого проверяем. Вызывается для всех вышеперечисленных жанров.

## 4. test_add_new_book_add_book_one_more_time_not_possible

Метод для тестирования метода add_new_book. Проверяет, что невозможно добавить одну и ту же книгу несколько раз.

## 5. test_add_new_book_name_more_then0_and_less_then41_true

Метод для тестирования метода add_new_book. Проверяет, что можно добавить книгу, если длина её названия в диапозоне 1-40 символов. Принимает параметр name - название книги. Вызывается для следующего набора данных: `['Я', 'Мы', 'Гордость и предубеждение', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa']`

## 6. test_add_new_book_name_more_then40_false

Метод для тестирования метода add_new_book. Проверяет, что нельзя добавить книгу, если в ее названии более 40 символов. Принимает параметр name - название книги. Вызывается для следующего набора данных: `['aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaи еще немного символов']`

## 7. test_set_book_genre_true

Метод для тестирования метода set_book_genre. Проверяет, что книге устанавливается жанр из жанров, перечисленных в списке в поле genre.

## 8. test_set_book_genre_genre_is_not_exist_in_genre_list_false

Метод для тестирования метода set_book_genre. Проверяет, что невозможно установить книге жанр, если его нет в списке жанров в поле genre.

## 9. test_get_book_genre_true

Метод для тестирования метода get_book_genre. Проверяет, что можно получить жанр книги по ее названию.

## 10. test_get_books_with_specific_genre_true

Метод для тестирования метода get_books_with_specific_genre. Проверяет, что можно получить список книг, с определенным жанром.

## 11. test_get_books_genre_return_all_books_with_genres

Метод для тестирования метода get_books_genre. Проверяет, что можно получить содержимое поля books_genre, в котором будут названия добавленных книг и их жанры.

## 12. test_get_books_for_children_return_all_books_for_children

Метод для тестирования метода get_books_for_children. Проверяет, что можно получить список книг, жанр которых не содержится в списке genre_age_rating.

## 13. test_add_books_in_favorite_true

Метод для тестирования метода add_book_in_favorites. Проверяем, что ранее добавленную книгу можно добавить в список избранных книг.

## 14. test_delete_book_from_favorites_true

Метод для тестирования метода delete_book_from_favorites. Проверяет, что из списка избранных книг можно удалить книгу.

## 15. test_get_list_of_favorites_books_return_list_of_favorite_books

Метод для тестирования метода get_list_of_favorites_books. Проверяет, что можно получить список всех добавленных в избранное книг.
