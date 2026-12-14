from fastapi import APIRouter, Depends, HTTPException
from app.deps import get_permission_service
from app.services.permission import PermissionService

router = APIRouter(prefix="/api/permissions", tags=["permissions-api"])


@router.post("/{number}/revoke")
async def revoke_permission(
    number: str,
    service: PermissionService = Depends(get_permission_service),
):
    ok = await service.revoke(number)
    if not ok:
        raise HTTPException(status_code=404, detail="Разрешение не найдено")
    return {"success": True, "message": f"Разрешение {number} аннулировано"}