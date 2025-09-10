# Online Library Management System

A dynamic Python-based application to manage books, users, and borrowing in a library. This project covers Python fundamentals, object-oriented programming (OOP), file handling, and sets the foundation for integrating ORMs and web frameworks.

---

## **Features**

- Add, remove, and list books (Admin functionality)
- Borrow and return books (User functionality)
- Save and load library data using JSON files
- Object-oriented design with `Book`, `User`, and `Admin` classes
- Foundation for implementing:
  - One-to-many and many-to-many relationships
  - Database integration using ORM
  - Web API with Flask or Django

---

## **Project Structure**

```text
Online_Library_Management_System/
│
├── main.py              # Entry point of the application
├── models.py            # Python classes: Book, User, Admin
├── utils.py             # Helper functions (file handling, etc.)
├── library_data.json    # Temporary storage for books and users
└── requirements.txt     # List of Python dependencies

Installation

Clone the repository (or download project folder)

Navigate to the project folder:

cd Online_Library_Management_System

Install dependencies (if any listed in requirements.txt):

Usage

Open main.py and run the program:

python main.py

Admin can add books:

admin.add_book(Book("Python 101", "John Doe", "Programming", "12345"))

Users can borrow and return books:

user.borrow_book(book)
user.return_book(book)

All data is stored in library_data.json for persistence.

Next Steps / Future Improvements

Integrate SQLAlchemy ORM for database management

Implement one-to-many (Author → Books) and many-to-many (Users ↔ Books) relationships

Add command-line menu for user interaction

Build a Flask/Django API for web access

Add unit tests for all functionality

License

This project is open-source and free to use for learning and practice purposes.


---

If you want, I can also **write a shorter, beginner-friendly README** that’s perfect for GitHub so it looks professional and beginner-friendly.  


