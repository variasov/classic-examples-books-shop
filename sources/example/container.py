import psycopg

from classic.composites import Namespace
from classic.falcon_integration import SpecificationRegistry
from classic.operations import Operation
from classic.db_utils import ScopedConnection, ConnectionPool
from classic import db_tools

from . import settings, use_cases, db, api

import logging
logger = logging.getLogger('waitress')
logger.setLevel(logging.INFO)

container = Namespace()
container.settings = settings.Settings()

# DB
container.db_conn_pool = lambda: ConnectionPool(
    lambda: psycopg.connect(container.settings.DB_URL)
)
container.db_conn = lambda: ScopedConnection(container.db_conn_pool())
container.queries = lambda: db_tools.Engine(container.settings.SQL_DIR_PATH)
container.books_repo = lambda: db.BooksRepo(
    conn=container.db_conn(),
    queries=container.queries(),
)

# App
container.operation = lambda: Operation(container.db_conn())
container.register_book = lambda: use_cases.RegisterBook(
    books=container.books_repo(),
    operation_=container.operation(),
)

# API
container.books_resource = lambda: api.BooksResource(
    register_book=container.register_book(),
    books_repo=container.books_repo(),
    # operation_=container.operation(),
)
container.wsgi = lambda: api.create_app(
    books=container.books_resource(),
)
container.serve_api = lambda: api.serve_api(
    container.wsgi(),
    container.settings,
)
