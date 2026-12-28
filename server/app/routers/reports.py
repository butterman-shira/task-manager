from fastapi import APIRouter

from app.services import report_service

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("")
async def get_summary():
    return await report_service.get_summary()