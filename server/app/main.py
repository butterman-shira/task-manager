from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordBearer
from app.routers.tasks import router as tasks_router
from app.middlewares.auth import auth_middleware
from app.routers.auth import router as auth_router
from app.routers.projects import router as projects_router
from app.routers.users import router as users_router

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
protected = [Depends(oauth2_scheme)]

app = FastAPI()
app.middleware("http")(auth_middleware)

app.include_router(tasks_router, dependencies=protected)
app.include_router(auth_router)
app.include_router(projects_router, dependencies=protected)
app.include_router(users_router, dependencies=protected)


@app.get("/health")
def check_health():
    return {"status": "ok"}