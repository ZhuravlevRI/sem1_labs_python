class Book:
    def __init__(self, title: str, author: str, year: int, genre: str, isbn: str):
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.isbn = isbn

    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.year}, '{self.genre}', '{self.isbn}')"

    def __eq__(self, other):
        if not isinstance(other, Book):
            return False
        return (self.title == other.title and
                self.author == other.author and
                self.year == other.year and
                self.genre == other.genre and
                self.isbn == other.isbn)


class Library:
    def __init__(self):
        self.collection = BookCollection()
        self.index_dict = IndexDict(self.collection)

    def add_book(self, book: Book) -> None:
        self.collection.add_book(book)
        self.index_dict.update()

    def remove_book(self, index: int = -1) -> None:
        self.collection.rm_book(index)
        self.index_dict.update()

    def find_isbn(self, isbn: str) -> Book:
        return self.index_dict.find_isbn(isbn)

    def find_author(self, author: str) -> list[Book]:
        return self.index_dict.find_author(author)

    def find_year(self, year: int) -> list[Book]:
        return self.index_dict.find_year(year)

    def find_title(self, title: str) -> list[Book]:
        result = []
        for book in self.collection:
            if title.lower() in book.title.lower():
                result.append(book)
        return result

    def __len__(self):
        return len(self.collection)

    def __iter__(self):
        return iter(self.collection)

    def __getitem__(self, item):
        return self.collection[item]


class BookCollection:
    class BookCollectionError(Exception):
        pass

    def __init__(self, book_list: list[Book] = None):
        super().__init__()
        self.book_list = book_list or []

    def add_book(self, book: Book) -> None:
        self.book_list.append(book)

    def rm_book(self, index: int = -1):
        if len(self.book_list) == 0:
            raise self.BookCollectionError("Nothing to remove. The collection is empty")
        try:
            self.book_list.pop(index)
        except IndexError:
            raise self.BookCollectionError("Collection index out of range")

    def __getitem__(self, item):
        if isinstance(item, int) or isinstance(item, slice):
            try:
                return self.book_list[item]
            except IndexError:
                raise self.BookCollectionError("Collection index out of range")
        else:
            raise self.BookCollectionError(f"Collection indices must be integers or slices, got {type(item)} instead")

    def __len__(self):
        return len(self.book_list)

    def __iter__(self):
        return iter(self.book_list)

    def __repr__(self):
        return f"BookCollection({self.book_list})"


class IndexDict:
    def __init__(self, collection: BookCollection):
        self.collection = collection
        self.isbn = {}
        self.author = {}
        self.year = {}
        self.update()

    def update(self):
        self.isbn.clear()
        self.author.clear()
        self.year.clear()

        for book in self.collection:
            self.isbn[book.isbn] = book

            if book.author not in self.author:
                self.author[book.author] = []
            self.author[book.author].append(book)

            if book.year not in self.year:
                self.year[book.year] = []
            self.year[book.year].append(book)

    def find_isbn(self, isbn: str) -> Book:
        return self.isbn.get(isbn)

    def find_author(self, author: str) -> list[Book]:
        return self.author.get(author, [])

    def find_year(self, year: int) -> list[Book]:
        return self.year.get(year, [])
