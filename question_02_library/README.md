# Question 2: Library and authors

This is a standalone Django project. Each book has a foreign key to an author.

## Run with uv

From this directory:

```bash
uv sync
uv run python manage.py migrate
uv run python manage.py seed_library
uv run python show_author.py 1
uv run python list_authors.py
```

The sample-data command is safe to run more than once. SQLite data is stored in
`db.sqlite3`, which is generated locally and is not committed.

