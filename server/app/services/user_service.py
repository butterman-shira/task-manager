from app.errors import ConflictError, NotFoundError
from app.repositories import user_repository
from app.schemas.user import UserCreate, UserUpdate
from app.security import hash_password


async def get_users():
    return await user_repository.get_all()


async def create_user(user: UserCreate):
    if await user_repository.get_by_username(user.username):
        raise ConflictError("שם המשתמש כבר תפוס")
    return await user_repository.add(
        user.username, user.full_name, hash_password(user.password), user.role
    )

async def update_user(user_id, user: UserUpdate, current_user_id):
    if user_id == current_user_id and user.role != "admin":
        raise ConflictError("אי אפשר להסיר מעצמך את הרשאת המנהל")
    if not await user_repository.update(user_id, user.full_name, user.role):
        raise NotFoundError("המשתמש לא נמצא")


async def delete_user(user_id, current_user_id):
    if user_id == current_user_id:
        raise ConflictError("אי אפשר למחוק את עצמך")
    if not await user_repository.delete(user_id):
        raise NotFoundError("המשתמש לא נמצא")