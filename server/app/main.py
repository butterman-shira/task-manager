from pathlib import Path
from fastapi import Depends, FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.security import OAuth2PasswordBearer
from app.routers.tasks import router as tasks_router
from app.middlewares.auth import auth_middleware
from app.middlewares.log import log_middleware
from app.routers.auth import router as auth_router
from app.routers.projects import router as projects_router
from app.routers.users import router as users_router
from app.routers.reports import router as reports_router
from app.errors import AppError

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
protected = [Depends(oauth2_scheme)]

app = FastAPI()
app.middleware("http")(auth_middleware)
app.middleware("http")(log_middleware)
@app.exception_handler(AppError)
async def handle_app_error(request: Request, error: AppError):
    return JSONResponse(status_code=error.status_code, content={"detail": str(error)})

app.include_router(tasks_router, dependencies=protected)
app.include_router(auth_router)
app.include_router(projects_router, dependencies=protected)
app.include_router(users_router, dependencies=protected)
app.include_router(reports_router, dependencies=protected)

@app.get("/health")
def check_health():
    return {"status": "ok"}

CLIENT_PAGE = Path(__file__).resolve().parents[2] / "client" / "index.html"


@app.get("/", include_in_schema=False)
async def client_page():
    return FileResponse(CLIENT_PAGE)