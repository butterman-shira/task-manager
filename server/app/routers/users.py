from fastapi import APIRouter, Depends
from app.permissions import require_role
from app.schemas.user import UserCreate
from app.services import user_service

router = APIRouter(prefix="/users", tags=["users"])


@router.get("", dependencies=[Depends(require_role("admin"))])
async def get_users():
    return await user_service.get_users()


@router.post("", status_code=201, dependencies=[Depends(require_role("admin"))])
async def create_user(user: UserCreate):
    return await user_service.create_user(user)