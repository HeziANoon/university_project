from dotenv import load_dotenv
import os
from urllib.parse import quote_plus

load_dotenv()


class Settings:
    APP_TITLE: str = "АИС ОхотУчёт"

    # Приоритет подключения к БД:
    #   1) DATABASE_URL — готовая строка подключения (любая СУБД, async-драйвер);
    #   2) DB_* — PostgreSQL (так работает docker compose, DB_HOST=db);
    #   3) ничего не задано — локальный SQLite-файл (PostgreSQL не нужен).
    DATABASE_URL_OVERRIDE: str = os.getenv("DATABASE_URL", "")
    DB_HOST: str = os.getenv("DB_HOST", "")
    DB_PORT: str = os.getenv("DB_PORT", "") or "5432"
    DB_USER: str = os.getenv("DB_USER", "") or "postgres"
    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "")
    DB_DATABASE_NAME: str = os.getenv("DB_DATABASE_NAME", "") or "postgres"

    SQLITE_URL: str = "sqlite+aiosqlite:///./ohotuchet.db"
    SQL_ECHO: bool = os.getenv("SQL_ECHO") == "1"

    @property
    def DATABASE_URL(self) -> str:
        if self.DATABASE_URL_OVERRIDE:
            return self.DATABASE_URL_OVERRIDE
        if not self.DB_HOST:
            return self.SQLITE_URL
        user = quote_plus(self.DB_USER)
        password = quote_plus(self.DB_PASSWORD)
        return (
            f"postgresql+asyncpg://{user}:{password}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_DATABASE_NAME}"
        )

    STATIC_DIR: str = "static"
    UPLOAD_DIR: str = "static/uploads"
    TEMPLATES_DIR: str = "templates"


settings = Settings()
