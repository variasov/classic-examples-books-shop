import os

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DB_URL: str
    API_HOST: str = '127.0.0.1'
    API_PORT: int = 8000

    @property
    def SQL_DIR_PATH(self) -> str:
        return os.path.join(os.path.dirname(__file__), 'sql')

    class Config:
        env_file = '.env'
        env_file_encoding = 'utf-8'
        extra = 'allow'
