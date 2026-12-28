from fastapi import APIRouter, Depends
from app.permissions import require_role
from app.schemas.user import UserCreate, UserUpdate
from app.services import user_service

router = APIRouter(prefix="/users", tags=["users"])


@router.get("", dependencies=[Depends(require_role("admin"))])
async def get_users():
    return await user_service.get_users()


@router.post("", status_code=201, dependencies=[Depends(require_role("admin"))])
async def create_user(user: UserCreate):
    return await user_service.create_user(user)

@router.put("/{user_id}", status_code=204)
async def update_user(
    user_id: int, user: UserUpdate, admin: dict = Depends(require_role("admin"))
):
    await user_service.update_user(user_id, user, int(admin["sub"]))


@router.delete("/{user_id}", status_code=204)
async def delete_user(user_id: int, admin: dict = Depends(require_role("admin"))):
    await user_service.delete_user(user_id, int(admin["sub"]))