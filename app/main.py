import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.core.config import settings
from app.core.database import engine, Base, _add_missing_columns
from app.core.seed import seed_demo_data
from app.routers import pages, permissions, permissions_api, hunters, reports, reports_api
import app.models.models  # noqa: F401 — регистрация моделей в metadata


app = FastAPI(title=settings.APP_TITLE)

os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
app.mount("/static", StaticFiles(directory=settings.STATIC_DIR), name="static")


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        await conn.run_sync(_add_missing_columns)
    await seed_demo_data()


app.include_router(pages.router)
app.include_router(permissions.router)
app.include_router(permissions_api.router)
app.include_router(hunters.router)
app.include_router(reports.router)
app.include_router(reports_api.router)
