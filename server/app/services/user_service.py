from app.errors import ConflictError
from app.repositories import user_repository
from app.schemas.user import UserCreate
from app.security import hash_password


async def get_users():
    return await user_repository.get_all()


async def create_user(user: UserCreate):
    if await user_repository.get_by_username(user.username):
        raise ConflictError("שם המשתמש כבר תפוס")
    return await user_repository.add(
        user.username, user.full_name, hash_password(user.password), user.role
    )