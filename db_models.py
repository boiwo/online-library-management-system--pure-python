# db_models.py
from sqlalchemy import Column, Integer, String, Boolean, Table, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

# --- Association tables ---
favorites_table = Table(
    "favorites", Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id")),
    Column("book_id", Integer, ForeignKey("books.id"))
)

borrowed_table = Table(
    "borrowed_books", Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id")),
    Column("book_id", Integer, ForeignKey("books.id"))
)


# --- Book ---
class BookDB(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    genre = Column(String, nullable=True)
    isbn = Column(String, unique=True, nullable=False)
    available = Column(Boolean, default=True)

    favorited_by = relationship("UserDB", secondary=favorites_table, back_populates="favorites")
    borrowed_by = relationship("UserDB", secondary=borrowed_table, back_populates="borrowed_books")

    def __repr__(self):
        status = "Available" if self.available else "Borrowed"
        return f"<Book(title='{self.title}', isbn={self.isbn}, {status})>"


# --- User ---
class UserDB(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=True)
    role = Column(String, default="user")  # user | admin

    favorites = relationship("BookDB", secondary=favorites_table, back_populates="favorited_by")
    borrowed_books = relationship("BookDB", secondary=borrowed_table, back_populates="borrowed_by")

    def borrow(self, book: BookDB):
        if not book.available:
            return False
        book.available = False
        self.borrowed_books.append(book)
        return True

    def return_book(self, book: BookDB):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            book.available = True
            return True
        return False

    def favorite(self, book: BookDB):
        if book not in self.favorites:
            self.favorites.append(book)
            return True
        return False

    def unfavorite(self, book: BookDB):
        if book in self.favorites:
            self.favorites.remove(book)
            return True
        return False

    def __repr__(self):
        return f"<User(id={self.id}, name='{self.name}', role={self.role})>"


# --- Admin ---
class AdminDB(UserDB):
    __tablename__ = "admins"
    id = Column(Integer, ForeignKey("users.id"), primary_key=True)

    __mapper_args__ = {"polymorphic_identity": "admin"}

    @classmethod
    def default_admin(cls):
        return cls(name="admin", email="admin@example.com", role="admin")

    def add_book_to_library(self, session, book: BookDB):
        existing = session.query(BookDB).filter_by(isbn=book.isbn).first()
        if existing:
            return False
        session.add(book)
        session.commit()
        return True

    def remove_book_from_library(self, session, isbn: str):
        book = session.query(BookDB).filter_by(isbn=isbn).first()
        if not book:
            return False
        session.delete(book)
        session.commit()
        return True
