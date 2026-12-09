import argparse
import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore.settings")
django.setup()

from catalog.models import Book

parser = argparse.ArgumentParser(description="Display one book by its primary key.")
parser.add_argument("id", type=int, help="Primary key of the book")
book_id = parser.parse_args().id

try:
    book = Book.objects.get(pk=book_id)
except Book.DoesNotExist:
    print(f"No book found with ID {book_id}.")
else:
    print(f"ID: {book.pk}")
    print(f"Title: {book.title}")
    print(f"Author: {book.author}")
    print(f"Published date: {book.published_date}")
    print(f"ISBN: {book.isbn}")

