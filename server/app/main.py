from fastapi import FastAPI

from app.routers.projects import router as projects_router

app = FastAPI()
app.include_router(projects_router)


@app.get("/health")
def check_health():
    return {"status": "ok"}