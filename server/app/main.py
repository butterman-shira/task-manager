from fastapi import FastAPI
from app.routers.auth import router as auth_router
from app.routers.projects import router as projects_router
from app.routers.users import router as users_router

app = FastAPI()
app.include_router(auth_router)
app.include_router(projects_router)
app.include_router(users_router)


@app.get("/health")
def check_health():
    return {"status": "ok"}