from fastapi import APIRouter, Depends
from app.schemas.project import ProjectCreate
from app.services import project_service
from app.permissions import require_role

router = APIRouter(prefix="/projects", tags=["projects"])


@router.get("")
async def get_projects():
    return await project_service.get_projects()


@router.post("", status_code=201, dependencies=[Depends(require_role("admin"))])
async def create_project(project: ProjectCreate):
    return await project_service.create_project(project)