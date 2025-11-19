from typing import Sequence

from classic.domain import Criteria
from classic.components import component
from classic.db_tools import Engine

from .entities import Book


@component
class BooksRepo:
    db: Engine

    def find(
        self,
        by: Criteria[Book],
        order_by: str = None,
        limit: int = None,
        offset: int = None,
    ) -> Sequence[Book]:
        result = self.db.queries.books.find(
            filters=by,
            order_by=order_by,
            limit=limit,
            offset=offset,
        )
        return [Book(*row) for row in result.many()]

    def save(self, book: Book) -> Book:
        with self.db.transaction():
            book_id = self.db.queries.books.save(
                **book.__dict__,
            ).scalar()
            if book.id is None and book_id:
                book.id = book_id

            self.db.queries.books.save_authors(
                (author.__dict__ for author in book.authors),
            )

        return book
