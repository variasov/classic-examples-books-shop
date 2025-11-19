from pydantic import BaseModel

from classic.components import component, no_init
from classic.operations import operation
from classic.scenarios import scenario, Return

from .entities import Book, Author
from . import db


class CreateBookParams(BaseModel):
    text: str
    authors: list[Author]


class CreateBookResult(BaseModel):
    id: int


@component
class RegisterBook:
    books: db.BooksRepo

    # Входные параметры
    params: CreateBookParams = no_init(default=None)
    client: Client = no_init(default=None)

    # Контекст сценария
    new_book: Book = no_init(default=None)

    @operation
    @scenario
    def run(self):
        self._get_project()
        self._check_permissions()
        self._save()

    def _parse_book(self):
        self.new_book = Book('some_title')

    def _parse_authors(self):
        for name, surname in [('Ivan', 'Ivanovich'),
                              ('Alexandr', 'Pushkin')]:
            self.new_book.authors.append(
                Author(name, surname)
            )

        if len(self.new_book.authors) > 3:
            raise Return('Some result')

    def _save(self):
        self.books.save(self.new_book)
