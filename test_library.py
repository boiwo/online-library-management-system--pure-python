# test_library.py
import os
import pytest
from utils import save_books, save_users, load_books, load_users
from models import Book, User, Admin
from library import Library

# ---- setup ----
def setup_function():
    save_books([], filename="library_data.json")
    save_users([], filename="users_data.json")

# ---- Borrow / Return ----
def test_borrow_and_return():
    lib = Library()
    b = Book("Test Book", "Author", "Genre", "ISBN-TEST")
    lib.books.append(b)
    u = lib.register_user("Tester", "t@example.com")
    assert lib.borrow_book(u.id, b.isbn)
    assert not b.available
    assert lib.return_book(u.id, b.isbn)
    assert b.available

def test_borrow_unavailable():
    lib = Library()
    b = Book("Locked", "Auth", "G", "ISBN-LOCK")
    b.available = False
    lib.books.append(b)
    u = lib.register_user("U1")
    assert not lib.borrow_book(u.id, b.isbn)

def test_return_not_owned():
    lib = Library()
    b = Book("Unowned", "Auth", "G", "ISBN-U")
    lib.books.append(b)
    u = lib.register_user("U1")
    assert not lib.return_book(u.id, b.isbn)

# ---- Favorites ----
def test_favorite_and_unfavorite():
    lib = Library()
    b = Book("Fav", "A", "G", "ISBN-FAV")
    lib.books.append(b)
    u = lib.register_user("UFav")
    assert lib.favorite(u.id, b.isbn)
    assert b.isbn in u.favorites
    assert u.id in b.favorited_by
    assert lib.unfavorite(u.id, b.isbn)
    assert b.isbn not in u.favorites

def test_favorite_invalid_user():
    lib = Library()
    b = Book("F", "A", "G", "ISBN-X")
    lib.books.append(b)
    assert not lib.favorite(999, b.isbn)

# ---- Admin add/remove ----
def test_admin_add_and_remove_book():
    lib = Library()
    admin = Admin.default_admin()
    b = Book("AdminBook", "Admin", "G", "ISBN-ADM")
    assert lib.add_book(admin, b)
    assert b in lib.books
    assert lib.remove_book(admin, b.isbn)
    assert b not in lib.books

def test_admin_cannot_add_duplicate_isbn():
    lib = Library()
    admin = Admin.default_admin()
    b1 = Book("B1", "A", "G", "DUP")
    b2 = Book("B2", "A", "G", "DUP")
    assert lib.add_book(admin, b1)
    assert not lib.add_book(admin, b2)

def test_remove_nonexistent_book():
    lib = Library()
    admin = Admin.default_admin()
    assert not lib.remove_book(admin, "NOPE")

# ---- Users ----
def test_register_users_increments_ids():
    lib = Library()
    u1 = lib.register_user("U1")
    u2 = lib.register_user("U2")
    assert u2.id == u1.id + 1

def test_user_email_property():
    u = User(1, "Alice", "alice@example.com")
    assert u.email == "alice@example.com"

# ---- Search ----
def test_search_books_by_title():
    lib = Library()
    lib.books.append(Book("Python Basics", "X", "G", "ISBN1"))
    lib.books.append(Book("Java Intro", "Y", "G", "ISBN2"))
    results = lib.search_by_title("python")
    assert any("Python" in b.title for b in results)

def test_search_returns_empty_for_no_match():
    lib = Library()
    lib.books.append(Book("OnlyOne", "X", "G", "ISBN3"))
    results = lib.search_by_title("zzz")
    assert results == []

# ---- Persistence ----
def test_save_and_load_books():
    books = [Book("Persist", "A", "G", "P-1")]
    save_books(books)
    loaded = load_books()
    assert loaded[0].title == "Persist"

def test_save_and_load_users():
    u = User(1, "Saver", "saver@example.com")
    save_users([u])
    loaded = load_users()
    assert loaded[0].name == "Saver"

# ---- Many-to-many consistency ----
def test_favorites_are_symmetric():
    lib = Library()
    b = Book("Sym", "A", "G", "S-1")
    lib.books.append(b)
    u = lib.register_user("SymUser")
    lib.favorite(u.id, b.isbn)
    assert b.isbn in u.favorites
    assert u.id in b.favorited_by

# ---- Edge Cases ----
def test_borrow_invalid_user():
    lib = Library()
    b = Book("Book", "A", "G", "B-1")
    lib.books.append(b)
    assert not lib.borrow_book(999, b.isbn)

def test_return_invalid_user():
    lib = Library()
    b = Book("Book", "A", "G", "B-2")
    lib.books.append(b)
    assert not lib.return_book(999, b.isbn)

def test_borrow_invalid_book():
    lib = Library()
    u = lib.register_user("Invalid")
    assert not lib.borrow_book(u.id, "NOPE")

def test_return_invalid_book():
    lib = Library()
    u = lib.register_user("Invalid")
    assert not lib.return_book(u.id, "NOPE")

# ---- String representations ----
def test_book_str_includes_title():
    b = Book("StrTitle", "A", "G", "S-2")
    assert "StrTitle" in str(b)

def test_user_repr_includes_id_and_name():
    u = User(5, "Bob")
    s = repr(u)
    assert "id=5" in s
    assert "Bob" in s

# ---- Seed ----
def test_seed_defaults_adds_books():
    lib = Library()
    lib.seed_defaults()
    assert len(lib.books) >= 3

# ---- JSON robustness ----
def test_load_books_on_missing_file(tmp_path):
    file = tmp_path / "missing.json"
    from utils import load_books
    assert load_books(str(file)) == []

def test_load_users_on_missing_file(tmp_path):
    file = tmp_path / "missing_users.json"
    from utils import load_users
    assert load_users(str(file)) == []

# ---- Admin role ----
def test_admin_role_is_admin():
    admin = Admin.default_admin()
    assert admin.role == "admin"

def test_admin_repr_inherits_from_user():
    admin = Admin(1, "Boss")
    assert "Boss" in repr(admin)

# ---- Multiple users borrowing ----
def test_multiple_users_borrow_return():
    lib = Library()
    b = Book("Shared", "A", "G", "SH-1")
    lib.books.append(b)
    u1 = lib.register_user("U1")
    u2 = lib.register_user("U2")

    assert lib.borrow_book(u1.id, b.isbn)
    assert not lib.borrow_book(u2.id, b.isbn)  # already borrowed
    assert lib.return_book(u1.id, b.isbn)
    assert lib.borrow_book(u2.id, b.isbn)

# ---- Ensure persistence after borrow ----
def test_borrow_updates_persistence():
    lib = Library()
    b = Book("Persist Borrow", "A", "G", "PB-1")
    lib.books.append(b)
    u = lib.register_user("PersistU")
    lib.borrow_book(u.id, b.isbn)

    reloaded = Library()
    found = reloaded.find_book_by_isbn("PB-1")
    assert found is not None and not found.available
