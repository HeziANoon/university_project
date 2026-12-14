from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.models import Quota


class QuotaRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> list[Quota]:
        result = await self.db.execute(select(Quota).order_by(Quota.id))
        return list(result.scalars().all())

    async def sum_current(self) -> int:
        result = await self.db.execute(select(func.sum(Quota.current)))
        return result.scalar() or 0

    async def sum_total(self) -> int:
        result = await self.db.execute(select(func.sum(Quota.total)))
        return result.scalar() or 0