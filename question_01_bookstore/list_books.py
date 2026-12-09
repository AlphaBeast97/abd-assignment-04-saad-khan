import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore.settings")
django.setup()

from catalog.models import Book

books = Book.objects.order_by("id")
if not books.exists():
    print("No books found. Run: uv run python manage.py seed_books")
else:
    for book in books:
        print(
            f"ID: {book.pk} | Title: {book.title} | Author: {book.author} | "
            f"Published: {book.published_date} | ISBN: {book.isbn}"
        )

