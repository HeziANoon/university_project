from fastapi.templating import Jinja2Templates
from app.core.config import settings

_MONTHS = ["января", "февраля", "марта", "апреля", "мая", "июня", "июля",
           "августа", "сентября", "октября", "ноября", "декабря"]


def ru_datetime(dt):
    """13 ноября 2025 в 14:30"""
    if not dt:
        return "—"
    return f"{dt.day} {_MONTHS[dt.month - 1]} {dt.year} в {dt:%H:%M}"


# Один общий экземпляр на все роутеры, чтобы фильтры были доступны во всех шаблонах
templates = Jinja2Templates(directory=settings.TEMPLATES_DIR)
templates.env.filters["ru_datetime"] = ru_datetime
