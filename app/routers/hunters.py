from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from app.core.config import settings
from app.deps import get_hunter_service
from app.services.hunter import HunterService

router = APIRouter(prefix="/hunters", tags=["hunters"])
templates = Jinja2Templates(directory=settings.TEMPLATES_DIR)


@router.get("")
async def get_hunters_page(
    request: Request,
    service: HunterService = Depends(get_hunter_service),
):
    hunters = await service.list_hunters()
    return templates.TemplateResponse(
        request, "hunters.html", context={"request": request, "hunters": hunters}
    )