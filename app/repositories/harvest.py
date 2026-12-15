from datetime import datetime, timedelta
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.models import HarvestEvent


class HarvestRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_recent(self, limit: int = 5) -> list[HarvestEvent]:
        result = await self.db.execute(
            select(HarvestEvent).order_by(HarvestEvent.timestamp.desc()).limit(limit)
        )
        return list(result.scalars().all())

    async def get_all(self) -> list[HarvestEvent]:
        result = await self.db.execute(
            select(HarvestEvent).order_by(HarvestEvent.timestamp.desc())
        )
        return list(result.scalars().all())

    async def count_since(self, days: int = 7) -> int:
        result = await self.db.execute(
            select(func.count(HarvestEvent.id))
            .where(HarvestEvent.timestamp >= datetime.utcnow() - timedelta(days=days))
        )
        return result.scalar() or 0
