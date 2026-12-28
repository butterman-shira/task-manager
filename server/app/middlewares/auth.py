import jwt
from fastapi import Request
from fastapi.responses import JSONResponse

from app.security import decode_token

PUBLIC_PATHS = {"/", "/login", "/health", "/docs", "/openapi.json"}


async def auth_middleware(request: Request, call_next):
    if request.url.path in PUBLIC_PATHS:
        return await call_next(request)

    token = request.headers.get("Authorization", "").removeprefix("Bearer ")
    try:
        request.state.user = decode_token(token)
    except jwt.ExpiredSignatureError:
        return JSONResponse(
            status_code=401, content={"detail": "פג תוקף ההתחברות, יש להתחבר מחדש"}
        )
    except jwt.InvalidTokenError:
        return JSONResponse(status_code=401, content={"detail": "יש להתחבר למערכת"})

    return await call_next(request)