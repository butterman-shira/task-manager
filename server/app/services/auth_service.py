from app.errors import AuthenticationError
from app.repositories import user_repository
from app.security import create_token, verify_password


async def login(username: str, password: str) -> str:
    password_hash = await user_repository.get_password_hash(username)
    if password_hash is None or not verify_password(password, password_hash):
        raise AuthenticationError("שם משתמש או סיסמה שגויים")
    user = await user_repository.get_by_username(username)
    return create_token(user)