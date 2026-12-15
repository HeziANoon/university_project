from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from app.core.templates import templates
from app.deps import get_dashboard_service
from app.services.dashboard import DashboardService

router = APIRouter(tags=["pages"])


@router.get("/", response_class=HTMLResponse)
async def get_dashboard_page(
    request: Request,
    service: DashboardService = Depends(get_dashboard_service),
):
    stats = await service.build_stats()
    return templates.TemplateResponse(
        request, "dashboard.html", context={"request": request, "stats": stats}
    )


@router.get("/map", response_class=HTMLResponse)
async def get_map_page(request: Request):
    return templates.TemplateResponse(request, "map.html", context={"request": request})