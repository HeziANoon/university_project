from dotenv import load_dotenv
import os
from urllib.parse import quote_plus

load_dotenv()


class Settings:
    APP_TITLE: str = "АИС ОхотУчёт"

    DB_HOST: str = os.getenv("DB_HOST", "localhost")
    DB_PORT: str = os.getenv("DB_PORT", "5432")
    DB_USER: str = os.getenv("DB_USER", "postgres")
    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "")
    DB_DATABASE_NAME: str = os.getenv("DB_DATABASE_NAME", "postgres")

    @property
    def DATABASE_URL(self) -> str:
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