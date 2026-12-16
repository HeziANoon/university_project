from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.permission import PermissionRepository
from app.repositories.quota import QuotaRepository
from app.repositories.harvest import HarvestRepository


class DashboardService:
    def __init__(self, db: AsyncSession):
        self.permission_repo = PermissionRepository(db)
        self.quota_repo = QuotaRepository(db)
        self.harvest_repo = HarvestRepository(db)

    async def build_stats(self) -> dict:
        total_harvested = await self.quota_repo.sum_current()
        total_limit = await self.quota_repo.sum_total() or 1
        active_permissions = await self.permission_repo.count_active()
        quotas = await self.quota_repo.get_all()
        events = await self.harvest_repo.get_recent(5)
        week_count = await self.harvest_repo.count_since(7)

        return {
            "week_count": week_count,
            "total_harvested": total_harvested,
            "total_limit": total_limit,
            "active_permissions": active_permissions,
            "progress_percent": round((total_harvested / total_limit) * 100, 1),
            "quotas": quotas,
            "events": events,
        }