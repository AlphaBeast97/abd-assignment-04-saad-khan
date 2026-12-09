# Question 1: Bookstore

This is a standalone Django project. Its `Book` model stores a title, author
name, publication date, and ISBN.

## Run with uv

From this directory:

```bash
uv sync
uv run python manage.py migrate
uv run python manage.py seed_books
uv run python list_books.py
uv run python show_book.py 1
```

The sample-data command is safe to run more than once. SQLite data is stored in
`db.sqlite3`, which is generated locally and is not committed.

