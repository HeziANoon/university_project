from sqlalchemy import select, update, func, case
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.models import Permission


class PermissionRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, permission: Permission) -> Permission:
        self.db.add(permission)
        await self.db.commit()
        await self.db.refresh(permission)
        return permission

    async def get_all(self) -> list[Permission]:
        result = await self.db.execute(select(Permission).order_by(Permission.id.desc()))
        return list(result.scalars().all())

    async def get_all_asc(self) -> list[Permission]:
        result = await self.db.execute(select(Permission).order_by(Permission.id))
        return list(result.scalars().all())

    async def get_by_number(self, number: str) -> Permission | None:
        result = await self.db.execute(select(Permission).where(Permission.number == number))
        return result.scalar_one_or_none()

    async def number_exists(self, number: str) -> bool:
        result = await self.db.execute(select(Permission.id).where(Permission.number == number))
        return result.first() is not None

    async def revoke(self, number: str) -> int:
        query = (
            update(Permission)
            .where(Permission.number == number)
            .values(status="Завершено")
        )
        result = await self.db.execute(query)
        await self.db.commit()
        return result.rowcount

    async def count_active(self) -> int:
        result = await self.db.execute(
            select(func.count(Permission.id)).where(Permission.status == "Активно")
        )
        return result.scalar() or 0

    async def get_hunters_stats(self):
        result = await self.db.execute(
            select(
                Permission.fio.label("hunter_fio"),
                func.count(Permission.id).label("total_permits"),
                func.sum(case((Permission.status == "Активно", 1), else_=0)).label("active_permits"),
                func.max(Permission.date).label("last_date"),
            )
            .group_by(Permission.fio)
            .order_by(Permission.fio)
        )
        return result.all()
