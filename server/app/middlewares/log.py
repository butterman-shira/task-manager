import logging

from fastapi import Request

logger = logging.getLogger("requests")
logger.setLevel(logging.INFO)
handler = logging.FileHandler("requests.log", encoding="utf-8")
handler.setFormatter(logging.Formatter("%(asctime)s | %(message)s"))
logger.addHandler(handler)


async def log_middleware(request: Request, call_next):
    status = 500
    try:
        response = await call_next(request)
        status = response.status_code
        return response
    finally:
        user = getattr(request.state, "user", None)
        username = user["username"] if user else "anonymous"
        logger.info(f"{username} | {request.method} | {request.url.path} | {status}")