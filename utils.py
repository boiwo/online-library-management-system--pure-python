import json
from models import Book, User

# Save list of books
def save_books(books, filename="library_data.json"):
    with open(filename, "w") as f:
        json.dump([b.to_dict() for b in books], f, indent=2)

# Load books
def load_books(filename="library_data.json"):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
            return [Book.from_dict(b) for b in data]
    except FileNotFoundError:
        return []

# Save users
def save_users(users, filename="users_data.json"):
    with open(filename, "w") as f:
        json.dump([u.to_dict() for u in users], f, indent=2)

# Load users
def load_users(filename="users_data.json"):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
            return [User.from_dict(u) for u in data]
    except FileNotFoundError:
        return []
