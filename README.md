# АИС ОхотУчёт

Учебный проект: АИС учёта охотничьих ресурсов на FastAPI + PostgreSQL.

## Стек

Python 3.12, FastAPI, SQLAlchemy 2 (async), asyncpg, PostgreSQL 16, Jinja2, Docker.

## Запуск

```bash
cp .env.example .env      # указать DB_* (см. ниже)
docker compose up -d --build
```

Приложение: <http://localhost:8000> · Swagger: <http://localhost:8000/docs>

Остановить: `docker compose down` (с `-v` — удалит БД и uploads).

## Конфигурация (`.env`)

```env
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASSWORD=your_password
DB_DATABASE_NAME=ohotouchet
```

Внутри Docker `DB_HOST` переопределяется на `db` автоматически.

## Запуск без Docker

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

## Структура

```
app/
├── main.py          # сборка FastAPI
├── deps.py          # DI-провайдеры
├── core/            # config, database
├── models/          # ORM
├── schemas/         # Pydantic
├── repositories/    # SQL-запросы
├── services/        # бизнес-логика
└── routers/         # HTTP
templates/ static/
```

Слои: `routers → services → repositories → models`.

## Маршруты

| Метод | Путь | Назначение |
|-------|------|------------|
| GET | `/` | Дашборд |
| GET | `/map` | Карта |
| GET | `/permissions` | Реестр разрешений |
| POST | `/permissions/issue` | Выдать разрешение |
| POST | `/api/permissions/{number}/revoke` | Аннулировать |
| GET | `/hunters` | Охотники |
| GET | `/reports` | Отчёты |

## Проверка

```bash
python -c "from app.main import app; print('OK')"     # smoke-тест

for p in / /map /permissions /hunters /reports /docs; do
  echo "$p -> $(curl -s -o /dev/null -w '%{http_code}' http://localhost:8000$p)"
done
```

## Ограничения

- Схема создаётся через `create_all` (без Alembic).
- Нет аутентификации.
- Загрузки в `static/uploads/` публичны.