from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.quota import QuotaRepository
from app.repositories.permission import PermissionRepository
from app.repositories.harvest import HarvestRepository


class ReportService:
    def __init__(self, db: AsyncSession):
        self.quota_repo = QuotaRepository(db)
        self.permission_repo = PermissionRepository(db)
        self.harvest_repo = HarvestRepository(db)

    async def build_report_data(self) -> dict:
        quotas = await self.quota_repo.get_all()
        return {
            "labels": [q.animal_type for q in quotas],
            "current": [q.current for q in quotas],
            "total": [q.total for q in quotas],
        }

    # --- Данные для CSV-выгрузок: (заголовок, строки) ---

    async def quotas_csv(self) -> tuple[list, list]:
        quotas = await self.quota_repo.get_all()
        rows = [
            (q.animal_type, q.current, q.total, max(q.total - q.current, 0),
             round(q.current / q.total * 100, 1) if q.total else 0)
            for q in quotas
        ]
        return ["Вид дичи", "Добыто", "Лимит", "Остаток", "Освоение, %"], rows

    async def permissions_csv(self) -> tuple[list, list]:
        perms = await self.permission_repo.get_all_asc()
        rows = [(p.number, p.fio, p.date, p.animal, p.status) for p in perms]
        return ["№ разрешения", "ФИО охотника", "Дата выдачи", "Вид дичи", "Статус"], rows

    async def hunters_csv(self) -> tuple[list, list]:
        stats = await self.permission_repo.get_hunters_stats()
        rows = [(h.hunter_fio, h.total_permits, h.active_permits or 0, h.last_date) for h in stats]
        return ["ФИО охотника", "Всего разрешений", "Активных", "Последняя выдача"], rows

    async def harvest_csv(self) -> tuple[list, list]:
        events = await self.harvest_repo.get_all()
        rows = [
            (e.hunter_fio, e.animal, e.weight_kg or "", e.district or "",
             e.timestamp.strftime("%Y-%m-%d %H:%M") if e.timestamp else "", e.status)
            for e in events
        ]
        return ["Охотник", "Вид дичи", "Вес, кг", "Район", "Дата и время", "Статус"], rows
