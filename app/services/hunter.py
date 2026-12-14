from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.permission import PermissionRepository


class HunterService:
    def __init__(self, db: AsyncSession):
        self.repo = PermissionRepository(db)

    async def list_hunters(self):
        return await self.repo.get_hunters_stats()