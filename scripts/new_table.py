
import asyncio
import sys
from pathlib import Path
from dotenv import load_dotenv

# определяем корневую папку проекта
PROJECT_DIR = Path(__file__).resolve().parent.parent

# добавляем корень проекта в пути импорта Python
sys.path.insert(0, str(PROJECT_DIR))

# загружаем настройки из .env
load_dotenv(PROJECT_DIR / ".env")

from database import engine, Base
import models  # регистрируем модели в Base.metadata


async def new_table():
    print("Подключение к базе данных...")

    try:
        async with engine.begin() as conn:
            print("Создание отсутствующих таблиц...")

            await conn.run_sync(Base.metadata.create_all)

        print("\nИнициализация завершена успешно!")
        print("Созданы или уже существуют таблицы:")

        for table_name in Base.metadata.tables:
            print(f"  - {table_name}")

    except Exception as error:
        print("\nОшибка при инициализации базы данных:")
        print(error)

        raise

    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(new_table())
