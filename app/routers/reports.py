from fastapi import APIRouter, Depends, Request
from app.core.templates import templates
from app.deps import get_report_service
from app.services.report import ReportService

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("")
async def get_reports_page(
    request: Request,
    service: ReportService = Depends(get_report_service),
):
    report_data = await service.build_report_data()
    return templates.TemplateResponse(
        request, "reports.html",
        context={"request": request, "report_data": report_data},
    )