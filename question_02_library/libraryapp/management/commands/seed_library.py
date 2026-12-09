from datetime import date

from django.core.management.base import BaseCommand

from libraryapp.models import Author, Book


class Command(BaseCommand):
    help = "Create or update the sample authors and books."

    def handle(self, *args, **options):
        authors = [
            {
                "name": "J. R. R. Tolkien",
                "birth_date": date(1892, 1, 3),
                "country": "United Kingdom",
            },
            {
                "name": "Jane Austen",
                "birth_date": date(1775, 12, 16),
                "country": "United Kingdom",
            },
            {
                "name": "Chinua Achebe",
                "birth_date": date(1930, 11, 16),
                "country": "Nigeria",
            },
        ]
        author_by_name = {}
        for data in authors:
            author, _ = Author.objects.update_or_create(
                name=data["name"],
                defaults=data,
            )
            author_by_name[author.name] = author

        books = [
            {
                "title": "The Hobbit",
                "author": author_by_name["J. R. R. Tolkien"],
                "published_date": date(1937, 9, 21),
                "isbn": "9780547928227",
            },
            {
                "title": "The Fellowship of the Ring",
                "author": author_by_name["J. R. R. Tolkien"],
                "published_date": date(1954, 7, 29),
                "isbn": "9780547928210",
            },
            {
                "title": "Pride and Prejudice",
                "author": author_by_name["Jane Austen"],
                "published_date": date(1813, 1, 28),
                "isbn": "9780141439518",
            },
            {
                "title": "Things Fall Apart",
                "author": author_by_name["Chinua Achebe"],
                "published_date": date(1958, 6, 17),
                "isbn": "9780385474542",
            },
        ]
        for book in books:
            Book.objects.update_or_create(isbn=book["isbn"], defaults=book)

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {len(authors)} authors and {len(books)} sample books."
            )
        )

