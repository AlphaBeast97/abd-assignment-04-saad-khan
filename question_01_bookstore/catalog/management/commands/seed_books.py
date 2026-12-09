from datetime import date

from django.core.management.base import BaseCommand

from catalog.models import Book


class Command(BaseCommand):
    help = "Create or update the sample bookstore books."

    def handle(self, *args, **options):
        books = [
            {
                "title": "The Hobbit",
                "author": "J. R. R. Tolkien",
                "published_date": date(1937, 9, 21),
                "isbn": "9780547928227",
            },
            {
                "title": "Pride and Prejudice",
                "author": "Jane Austen",
                "published_date": date(1813, 1, 28),
                "isbn": "9780141439518",
            },
            {
                "title": "Things Fall Apart",
                "author": "Chinua Achebe",
                "published_date": date(1958, 6, 17),
                "isbn": "9780385474542",
            },
        ]
        for book in books:
            Book.objects.update_or_create(isbn=book["isbn"], defaults=book)

        self.stdout.write(self.style.SUCCESS(f"Seeded {len(books)} sample books."))

