import random
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.models import Permission
from app.repositories.permission import PermissionRepository
from app.schemas.permission import PermissionCreate


class PermissionService:
    def __init__(self, db: AsyncSession):
        self.repo = PermissionRepository(db)

    async def issue(self, data: PermissionCreate) -> Permission:
        # Номер уникален: при коллизии генерируем заново
        while True:
            number = f"РЗР-2026-{random.randint(1000, 9999)}"
            if not await self.repo.number_exists(number):
                break
        date = datetime.now().strftime("%Y-%m-%d")

        permission = Permission(
            number=number,
            fio=data.hunter_fio,
            animal=data.animal_type,
            date=date,
            status="Активно",
        )
        return await self.repo.create(permission)

    async def list_all(self) -> list[Permission]:
        return await self.repo.get_all()

    async def revoke(self, number: str) -> bool:
        rowcount = await self.repo.revoke(number)
        return rowcount > 0