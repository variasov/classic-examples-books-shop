from typing import Literal

from falcon import App as FalconApp, Request, Response
from pydantic import BaseModel, conint
import spectree
import waitress

from classic.components import component
from classic.falcon_integration import (
    specification, register_error_handlers, register_specifications,
)

from . import use_cases, db, settings


class Author(BaseModel):
    name: str


class Book(BaseModel):
    text: str
    authors: list[Author]


class FindBooksParams(BaseModel):
    title: str = ''
    limit: conint(ge=0, le=100) = 25
    offset: conint(ge=0) = 0
    order_by: Literal['asc', 'desc'] = 'desc'


class FindBooksResult(BaseModel):
    books: list[Book]


@component
class BooksResource:
    register_book: use_cases.RegisterBook
    books_repo: db.BooksRepo

    @specification(
        json=use_cases.CreateBookParams,
        resp=spectree.Response(
            HTTP_200=use_cases.CreateBookResult,
            HTTP_403=None,
        ),
    )
    def on_post(self, req: Request, resp: Response):
        self.register_book.run(params=req.context.params)

    @specification(
        query=FindBooksParams,
        resp=spectree.Response(HTTP_200=FindBooksResult, HTTP_403=None),
    )
    def on_get(self, req: Request, resp: Response):
        params = req.context.params
        resp.media = self.db.queries.books.find(
            by_criteria=Book.are('some') & ~Book.are('another'),
            order_by=params.order_by,
            limit=params.limit,
            offset=params.offset,
        ).return_as().many()
        resp.media = {'good': 'work'}


def create_app(books: BooksResource):
    app = FalconApp()
    app = register_error_handlers(app)
    app = register_specifications(app)

    app.add_route('/books', books)

    return app


def serve_api(app, settings: settings.Settings):
    waitress.serve(app, host=settings.API_HOST, port=settings.API_PORT)
