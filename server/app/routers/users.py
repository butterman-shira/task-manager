from fastapi import APIRouter, HTTPException

from app.schemas.user import UserCreate
from app.services import user_service

router = APIRouter(prefix="/users", tags=["users"])


@router.get("")
async def get_users():
    return await user_service.get_users()


@router.post("", status_code=201)
async def create_user(user: UserCreate):
    try:
        return await user_service.create_user(user)
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error))