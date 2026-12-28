from fastapi import APIRouter, Depends

from app.permissions import require_role
from app.services import report_service

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("")
async def get_summary():
    return await report_service.get_summary()


@router.get("/activity", dependencies=[Depends(require_role("admin"))])
async def get_activity():
    return await report_service.get_activity()