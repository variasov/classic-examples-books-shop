from datetime import datetime, timedelta
from dataclasses import dataclass
from typing import Optional

from classic.components import factory, default
from classic.domain import criteria


@dataclass
class Author:
    name: str
    surname: str
    birthday: datetime
    died: Optional[datetime] = None

    @criteria
    def are_died_100_years_ago(self) -> bool:
        return datetime.now() - self.died > timedelta(days=365*100)


@dataclass
class Book:
    title: str
    id: Optional[int] = default(None)
    authors: list[Author] = factory(list)

    @criteria
    def is_short_titled(self):
        return self.title and len(self.title) <= 10

    @criteria
    def is_common_property(self):
        return all(
            author.are_died_100_years_ago()
            for author in self.authors
        )
