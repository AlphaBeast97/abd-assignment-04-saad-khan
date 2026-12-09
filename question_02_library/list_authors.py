import os

import django
from django.db.models import Count

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "library.settings")
django.setup()

from libraryapp.models import Author

authors = Author.objects.annotate(book_count=Count("books")).order_by("id")
if not authors.exists():
    print("No authors found. Run: uv run python manage.py seed_library")
else:
    for author in authors:
        print(f"{author.name} (ID: {author.pk}): {author.book_count} book(s)")

