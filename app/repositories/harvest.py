from sqlalchemy import select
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