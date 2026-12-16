from fastapi import APIRouter, Depends, HTTPException, Form, Request
from fastapi.responses import RedirectResponse, HTMLResponse
from app.core.templates import templates
from app.deps import get_permission_service
from app.services.permission import PermissionService
from app.schemas.permission import PermissionCreate

router = APIRouter(prefix="/permissions", tags=["permissions"])


@router.get("", response_class=HTMLResponse)
async def get_permissions_page(
    request: Request,
    service: PermissionService = Depends(get_permission_service),
):
    permissions = await service.list_all()
    return templates.TemplateResponse(
        request, "permissions.html",
        context={"request": request, "permissions": permissions},
    )


@router.post("/issue")
async def issue_permission(
    hunter_fio: str = Form(...),
    animal_type: str = Form(...),
    service: PermissionService = Depends(get_permission_service),
):
    data = PermissionCreate(hunter_fio=hunter_fio, animal_type=animal_type)
    await service.issue(data)
    return RedirectResponse(url="/permissions", status_code=303)


@router.post("/{number}/revoke")
async def revoke_permission(
    number: str,
    service: PermissionService = Depends(get_permission_service),
):
    ok = await service.revoke(number)
    if not ok:
        raise HTTPException(status_code=404, detail="Разрешение не найдено")
    return {"success": True, "message": f"Разрешение {number} аннулировано"}