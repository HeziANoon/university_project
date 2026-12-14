from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.quota import QuotaRepository


class ReportService:
    def __init__(self, db: AsyncSession):
        self.quota_repo = QuotaRepository(db)

    async def build_report_data(self) -> dict:
        quotas = await self.quota_repo.get_all()
        return {
            "labels": [q.animal_type for q in quotas],
            "current": [q.current for q in quotas],
            "total": [q.total for q in quotas],
        }