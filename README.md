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

Необязательные переменные:

- `DATABASE_URL` — готовая строка подключения, имеет приоритет над `DB_*`.
- `SQL_ECHO=1` — лог SQL-запросов.

Если не задано ни `DATABASE_URL`, ни `DB_HOST`, приложение работает на локальном SQLite
(файл `ohotuchet.db` создаётся сам, PostgreSQL не нужен).

## Запуск без Docker

```bash
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Без `.env` запустится на SQLite. Для PostgreSQL укажите `DB_HOST=localhost` и остальные `DB_*`.

При пустой БД автоматически создаются демо-данные (квоты, разрешения, события добычи) —
см. `app/core/seed.py`.

## Структура

```
app/
├── main.py          # сборка FastAPI
├── deps.py          # DI-провайдеры
├── core/            # config, database, templates (Jinja2 + фильтры), seed (демо-данные)
├── models/          # ORM
├── schemas/         # Pydantic
├── repositories/    # SQL-запросы
├── services/        # бизнес-логика
├── routers/         # HTTP
└── utils/           # csv_response (CSV-выгрузки)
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
| GET | `/api/reports/quotas.csv` | CSV: освоение квот |
| GET | `/api/reports/permissions.csv` | CSV: реестр разрешений |
| GET | `/api/reports/hunters.csv` | CSV: охотники |
| GET | `/api/reports/harvest.csv` | CSV: журнал добычи |

## Проверка

```bash
python -c "from app.main import app; print('OK')"     # smoke-тест

for p in / /map /permissions /hunters /reports /api/reports/quotas.csv /docs; do
  echo "$p -> $(curl -s -o /dev/null -w '%{http_code}' http://localhost:8000$p)"
done
```

## Ограничения

- Схема создаётся через `create_all` (без Alembic): новые колонки (например, `harvest_events.weight_kg`)
  в уже существующих таблицах не появятся — пересоздайте БД (`docker compose down -v`, либо удалите `ohotuchet.db`).
- Нет аутентификации.
- Загрузки в `static/uploads/` публичны.