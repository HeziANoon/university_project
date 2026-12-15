from datetime import datetime, timedelta
from sqlalchemy import select, func
from app.core.database import async_session
from app.models.models import Quota, Permission, HarvestEvent


async def seed_demo_data() -> None:
    """Если квот ещё нет (пустая БД) — наполняем демо-данными, чтобы страницы не были пустыми."""
    async with async_session() as db:
        if (await db.execute(select(func.count(Quota.id)))).scalar():
            return
        now = datetime.utcnow()
        db.add_all([
            Quota(animal_type="Лось", current=45, total=60),
            Quota(animal_type="Кабан", current=67, total=85),
            Quota(animal_type="Олень", current=35, total=56),
        ])
        db.add_all([
            Permission(number="РЗР-2026-1001", fio="Смирнов Алексей Иванович", animal="Лось", date="2026-10-02", status="Активно"),
            Permission(number="РЗР-2026-1002", fio="Иванов Михаил Петрович", animal="Кабан", date="2026-10-05", status="Активно"),
            Permission(number="РЗР-2026-1003", fio="Смирнов Алексей Иванович", animal="Олень", date="2026-10-11", status="Завершено"),
            Permission(number="РЗР-2026-1004", fio="Соколов Дмитрий Андреевич", animal="Олень", date="2026-11-01", status="Активно"),
        ])
        db.add_all([
            HarvestEvent(hunter_fio="Алексей Смирнов", animal="Лось", weight_kg=280, district="Северный", timestamp=now - timedelta(hours=20), status="Одобрено"),
            HarvestEvent(hunter_fio="Михаил Иванов", animal="Кабан", weight_kg=95, district="Южный", timestamp=now - timedelta(hours=23), status="Одобрено"),
            HarvestEvent(hunter_fio="Дмитрий Соколов", animal="Олень", weight_kg=145, district="Восточный", timestamp=now - timedelta(days=1, hours=18), status="Ожидает"),
            HarvestEvent(hunter_fio="Сергей Волков", animal="Кабан", weight_kg=110, district="Южный", timestamp=now - timedelta(days=2, hours=2), status="Одобрено"),
            HarvestEvent(hunter_fio="Николай Козлов", animal="Олень", weight_kg=165, district="Западный", timestamp=now - timedelta(days=3), status="Одобрено"),
        ])
        await db.commit()
