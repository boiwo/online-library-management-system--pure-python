
# library.py
from typing import List, Optional
from models import Book, User, Admin
from utils import load_books, save_books, load_users, save_users

class Library:
    def __init__(self):
        self.books: List[Book] = load_books()
        self.users: List[User] = load_users()

    # ---- Context Manager ----
    def __enter__(self):
        """Context manager entry — return the library instance."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """On exit, always save data (even if error occurs)."""
        save_books(self.books)
        save_users(self.users)
        return False  # don’t suppress exceptions

    # ---- Iterator ----
    def __iter__(self):
        """Return an iterator over the library's books."""
        return iter(self.books)

    # ---- Generator ----
    def iter_available_books(self):
        """Yield only available books one by one (generator)."""
        for book in self.books:
            if book.available:
                yield book

    # ---- books/users management ----
    def list_books(self) -> List[Book]:
        return self.books

    def find_book_by_isbn(self, isbn: str) -> Optional[Book]:
        return next((b for b in self.books if b.isbn == isbn), None)

    def find_user_by_id(self, user_id: int) -> Optional[User]:
        return next((u for u in self.users if u.id == user_id), None)

    def add_book(self, admin: Admin, book: Book) -> bool:
        ok = admin.add_book_to_library(book, self.books)
        if ok:
            save_books(self.books)
        return ok

    def remove_book(self, admin: Admin, isbn: str) -> bool:
        ok = admin.remove_book_from_library(isbn, self.books)
        if ok:
            save_books(self.books)
        return ok

    def register_user(self, name: str, email: str = "") -> User:
        next_id = max((u.id for u in self.users), default=0) + 1
        u = User(next_id, name, email)
        self.users.append(u)
        save_users(self.users)
        return u

    # ---- borrowing/favorites ----
    def borrow_book(self, user_id: int, isbn: str) -> bool:
        user = self.find_user_by_id(user_id)
        book = self.find_book_by_isbn(isbn)
        if not user or not book:
            return False
        ok = user.borrow(book)
        if ok:
            save_books(self.books)
            save_users(self.users)
        return ok

    def return_book(self, user_id: int, isbn: str) -> bool:
        user = self.find_user_by_id(user_id)
        book = self.find_book_by_isbn(isbn)
        if not user or not book:
            return False
        ok = user.return_book(book)
        if ok:
            save_books(self.books)
            save_users(self.users)
        return ok

    def favorite(self, user_id: int, isbn: str) -> bool:
        user = self.find_user_by_id(user_id)
        book = self.find_book_by_isbn(isbn)
        if not user or not book:
            return False
        user.favorite(book)
        save_books(self.books)
        save_users(self.users)
        return True

    def unfavorite(self, user_id: int, isbn: str) -> bool:
        user = self.find_user_by_id(user_id)
        book = self.find_book_by_isbn(isbn)
        if not user or not book:
            return False
        user.unfavorite(book)
        save_books(self.books)
        save_users(self.users)
        return True

    def search_by_title(self, query: str) -> List[Book]:
        q = query.lower()
        return [b for b in self.books if q in b.title.lower()]

    # ---- seed helper ----
    def seed_defaults(self):
        if not self.books:
            defaults = [
                Book("Python 101", "John Doe", "Programming", "978-0001"),
                Book("Learn Django", "Jane Smith", "Web", "978-0002"),
                Book("Data Science Intro", "A. Researcher", "Data", "978-0003"),
            ]
            admin = Admin.default_admin()
            for b in defaults:
                admin.add_book_to_library(b, self.books)
            save_books(self.books)


# ---- Demo runner ----
from models import Book, Admin

def main():
    with Library() as lib:   # ✅ context manager (auto-save on exit)
        lib.seed_defaults()

        print("📚 Welcome to the Online Library Management System!")
        print("Current books:")
        for b in lib:   # ✅ iterator support
            print(" -", b)

        # Create a user
        u = lib.register_user("Benard", "benard@example.com")
        print("\nUser registered:", u)

        # Borrow a book
        book_to_borrow = lib.books[0]
        if lib.borrow_book(u.id, book_to_borrow.isbn):
            print(f"\n✅ {u.name} borrowed '{book_to_borrow.title}'")

        # Admin adds a book
        admin = Admin.default_admin()
        new_book = Book("Clean Code", "Robert C. Martin", "Programming", "ISBN-CC")
        if lib.add_book(admin, new_book):
            print("\n📖 Admin added:", new_book)

        # Search
        print("\n🔍 Search results for 'Python':")
        for b in lib.search_by_title("Python"):
            print(" -", b)

        # Generator demo
        print("\n📖 Available books (generator demo):")
        for b in lib.iter_available_books():
            print(" -", b)


if __name__ == "__main__":
    main()

