import argparse
import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "library.settings")
django.setup()

from libraryapp.models import Author

parser = argparse.ArgumentParser(
    description="Display an author and all books written by that author."
)
parser.add_argument("id", type=int, help="Primary key of the author")
author_id = parser.parse_args().id

try:
    author = Author.objects.prefetch_related("books").get(pk=author_id)
except Author.DoesNotExist:
    print(f"No author found with ID {author_id}.")
else:
    print(f"Author: {author.name}")
    print(f"ID: {author.pk}")
    print(f"Birth date: {author.birth_date}")
    print(f"Country: {author.country}")
    print("Books:")
    books = author.books.order_by("id")
    if not books.exists():
        print("  No books found.")
    for book in books:
        print(
            f"  ID: {book.pk} | {book.title} | "
            f"Published: {book.published_date} | ISBN: {book.isbn}"
        )

