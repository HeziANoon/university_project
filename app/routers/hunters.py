from fastapi import APIRouter, Depends, Request
from app.core.templates import templates
from app.deps import get_hunter_service
from app.services.hunter import HunterService

router = APIRouter(prefix="/hunters", tags=["hunters"])


@router.get("")
async def get_hunters_page(
    request: Request,
    service: HunterService = Depends(get_hunter_service),
):
    hunters = await service.list_hunters()
    return templates.TemplateResponse(
        request, "hunters.html", context={"request": request, "hunters": hunters}
    )