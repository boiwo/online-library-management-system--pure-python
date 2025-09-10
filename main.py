from library import Library
from models import Book, Admin

def main():
    lib = Library()
    lib.seed_defaults()

    print("📚 Welcome to the Online Library Management System!")
    print("Current books:")
    for b in lib.books:
        print(" -", b)

    # Create a user
    u = lib.register_user("Benard", "benard@example.com")
    print("\nUser registered:", u)

    # Borrow a book
    book_to_borrow = lib.books[0]
    if lib.borrow_book(u.id, book_to_borrow.isbn):
        print(f"\n✅ {u.name} borrowed '{book_to_borrow.title}'")
    else:
        print("\n❌ Borrow failed")

    # Admin adds a book
    admin = Admin.default_admin()
    new_book = Book("Clean Code", "Robert C. Martin", "Programming", "ISBN-CC")
    if lib.add_book(admin, new_book):
        print("\n📖 Admin added:", new_book)

    # Search
    print("\n🔍 Search results for 'Python':")
    for b in lib.search_books("Python"):
        print(" -", b)

if __name__ == "__main__":
    main()

