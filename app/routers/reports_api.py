from fastapi import APIRouter, Depends
from app.deps import get_report_service
from app.services.report import ReportService
from app.utils.csv import csv_response

router = APIRouter(prefix="/api/reports", tags=["reports-api"])


@router.get("/quotas.csv")
async def download_quotas_report(service: ReportService = Depends(get_report_service)):
    header, rows = await service.quotas_csv()
    return csv_response("quotas", header, rows)


@router.get("/permissions.csv")
async def download_permissions_report(service: ReportService = Depends(get_report_service)):
    header, rows = await service.permissions_csv()
    return csv_response("permissions", header, rows)


@router.get("/hunters.csv")
async def download_hunters_report(service: ReportService = Depends(get_report_service)):
    header, rows = await service.hunters_csv()
    return csv_response("hunters", header, rows)


@router.get("/harvest.csv")
async def download_harvest_report(service: ReportService = Depends(get_report_service)):
    header, rows = await service.harvest_csv()
    return csv_response("harvest", header, rows)
