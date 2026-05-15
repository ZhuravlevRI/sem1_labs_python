import pytest
from books import Book, BookCollection, IndexDict


def test_create_book():
    book = Book("test title", "test author", 2025, "test genre", "123-456-789")
    assert book.title == "test title"
    assert book.author == "test author"
    assert book.year == 2025
    assert book.genre == "test genre"
    assert book.isbn == "123-456-789"


def create_test_books():
    return [
        Book("1984", "George Orwell", 1949, "Dystopian", "978-0-452-28423-4"),
        Book("Captain's Daughter", "Alexander Pushkin", 1836, "Novel", "978-5-389-04732-7"),
        Book("Crime and Punishment", "Fyodor Dostoevsky", 1866, "Novel", "978-5-389-02279-9"),
        Book("Evgeniy Onegin", "Alexander Pushkin", 1833, "Poem", "978-5-389-04903-1"),
    ]


def test_empty_collection_init():
    empty_collection = BookCollection()
    assert len(empty_collection) == 0
    assert empty_collection.book_list == []


def test_book_collection_init():
    books = create_test_books()
    book_collection = BookCollection(books.copy())
    assert len(book_collection) == 4
    assert book_collection.book_list == books


def test_add_book():
    empty_collection = BookCollection()

    book = Book("test title", "test author", 2025, "test genre", "123-456-789")
    empty_collection.add_book(book)
    assert len(empty_collection) == 1
    assert empty_collection[0] == book


def test_rm_book():
    books = create_test_books()
    book_collection = BookCollection(books.copy())
    book_collection.rm_book()  # Remove last book
    assert len(book_collection) == 3
    assert book_collection[0] == books[0]
    assert book_collection[1] == books[1]
    assert book_collection[2] == books[2]


def test_rm_book_idx():
    books = create_test_books()
    book_collection = BookCollection(books.copy())
    book_collection.rm_book(1)  # Remove index 1
    assert len(book_collection) == 3
    assert book_collection[0] == books[0]
    assert book_collection[1] == books[2]
    assert book_collection[2] == books[3]


def test_rm_empty():
    empty_collection = BookCollection()
    with pytest.raises(BookCollection.BookCollectionError) as e:
        empty_collection.rm_book()
    assert "Nothing to remove. The collection is empty" in str(e.value)


def test_rm_out_of_range():
    books = create_test_books()
    book_collection = BookCollection(books.copy())
    with pytest.raises(BookCollection.BookCollectionError) as e:
        book_collection.rm_book(128560)
    assert "Collection index out of range" in str(e.value)


def test_get_idx():
    books = create_test_books()
    book_collection = BookCollection(books.copy())
    assert book_collection[0] == books[0]
    assert book_collection[2] == books[2]
    assert book_collection[-1] == books[-1]


def test_get_slice():
    books = create_test_books()
    book_collection = BookCollection(books.copy())
    assert book_collection[1:3] == books[1:3]
    assert book_collection[:2] == books[:2]
    assert book_collection[2:] == books[2:]


def test_get_invalid():
    books = create_test_books()
    book_collection = BookCollection(books.copy())
    with pytest.raises(BookCollection.BookCollectionError) as e:
        book_collection["string"]
    assert "Collection indices must be integers or slices" in str(e.value)
    assert "str" in str(e.value)


def test_get_out_of_range():
    books = create_test_books()
    book_collection = BookCollection(books.copy())
    with pytest.raises(BookCollection.BookCollectionError) as e:
        book_collection[128560]
    assert "Collection index out of range" in str(e.value)


def test_len():
    books = create_test_books()
    book_collection = BookCollection(books.copy())
    empty_collection = BookCollection()
    assert len(book_collection) == 4
    assert len(empty_collection) == 0


def test_iteration():
    books = create_test_books()
    book_collection = BookCollection(books.copy())
    books_from_iteration = [book for book in book_collection]
    assert books_from_iteration == books


def test_repr():
    books = create_test_books()
    book_collection = BookCollection(books.copy())
    res = repr(book_collection)
    assert res.startswith("BookCollection([")
    assert "Captain" in res
    assert "Dostoevsky" in res


def test_indexdict_init():
    books = create_test_books()
    book_collection = BookCollection(books.copy())
    index_dict = IndexDict(book_collection)
    assert len(index_dict.isbn) == 4
    assert len(index_dict.author) == 3  # pushkin appears twice
    assert len(index_dict.year) == 4


def test_empty_indexdict_init():
    empty_collection = BookCollection()
    index_dict = IndexDict(empty_collection)

    assert len(index_dict.isbn) == 0
    assert len(index_dict.author) == 0
    assert len(index_dict.year) == 0

    assert not index_dict.find_isbn("")
    assert not index_dict.find_author("")
    assert not index_dict.find_year(0)


def test_find_isbn():
    books = create_test_books()
    book_collection = BookCollection(books.copy())
    index_dict = IndexDict(book_collection)
    book = index_dict.find_isbn("978-5-389-04903-1")
    assert book.title == "Evgeniy Onegin"


def test_find_isbn_nonexistent():
    books = create_test_books()
    book_collection = BookCollection(books.copy())
    index_dict = IndexDict(book_collection)
    book = index_dict.find_isbn("")
    assert not book


def test_find_author():
    books = create_test_books()
    book_collection = BookCollection(books.copy())
    index_dict = IndexDict(book_collection)

    pushkin_books = index_dict.find_author("Alexander Pushkin")
    assert len(pushkin_books) == 2
    assert pushkin_books[0].title == "Captain's Daughter"
    assert pushkin_books[1].title == "Evgeniy Onegin"

    orwell_books = index_dict.find_author("George Orwell")
    assert len(orwell_books) == 1
    assert orwell_books[0].title == "1984"
