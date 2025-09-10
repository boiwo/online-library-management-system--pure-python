# models.py
from typing import List, Dict

class Book:
    def __init__(self, title: str, author: str, genre: str, isbn: str, available: bool = True):
        self.title = title
        self.author = author
        self.genre = genre
        self.isbn = isbn
        self.available = available
        self.favorited_by = set()  # many-to-many demo (user ids)

    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return f"{self.title} — {self.author} (ISBN: {self.isbn}) [{status}]"

    def to_dict(self) -> Dict:
        return {
            "title": self.title,
            "author": self.author,
            "genre": self.genre,
            "isbn": self.isbn,
            "available": self.available,
            "favorited_by": list(self.favorited_by),
        }

    @classmethod
    def from_dict(cls, data: Dict):
        b = cls(data["title"], data["author"], data.get("genre", ""), data["isbn"], data.get("available", True))
        b.favorited_by = set(data.get("favorited_by", []))
        return b


class User:
    def __init__(self, user_id: int, name: str, email: str = ""):
        self.id = int(user_id)
        self.name = name
        self._email = email      # encapsulation example
        self.borrowed_isbns: List[str] = []
        self.favorites = set()   # set of ISBNs

    @property
    def email(self):
        return self._email

    def borrow(self, book: Book) -> bool:
        if not book.available:
            return False
        book.available = False
        self.borrowed_isbns.append(book.isbn)
        return True

    def return_book(self, book: Book) -> bool:
        if book.isbn in self.borrowed_isbns:
            self.borrowed_isbns.remove(book.isbn)
            book.available = True
            return True
        return False

    def favorite(self, book: Book):
        self.favorites.add(book.isbn)
        book.favorited_by.add(self.id)

    def unfavorite(self, book: Book):
        self.favorites.discard(book.isbn)
        book.favorited_by.discard(self.id)

    def to_dict(self) -> Dict:
        return {
            "id": self.id,
            "name": self.name,
            "email": self._email,
            "borrowed_isbns": self.borrowed_isbns,
            "favorites": list(self.favorites),
        }

    @classmethod
    def from_dict(cls, data: Dict):
        u = cls(data["id"], data["name"], data.get("email", ""))
        u.borrowed_isbns = data.get("borrowed_isbns", [])
        u.favorites = set(data.get("favorites", []))
        return u

    def __repr__(self):
        return f"User(id={self.id}, name={self.name!r})"


class Admin(User):
    def __init__(self, user_id: int, name: str, email: str = ""):
        super().__init__(user_id, name, email)
        self.role = "admin"

    @classmethod
    def default_admin(cls):
        return cls(0, "admin", "admin@example.com")

    def add_book_to_library(self, book: Book, library_books: List[Book]) -> bool:
        if any(b.isbn == book.isbn for b in library_books):
            return False
        library_books.append(book)
        return True

    def remove_book_from_library(self, isbn: str, library_books: List[Book]) -> bool:
        for b in list(library_books):
            if b.isbn == isbn:
                library_books.remove(b)
                return True
        return False


