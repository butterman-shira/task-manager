from fastapi import APIRouter, Depends, HTTPException
from app.schemas.project import ProjectCreate
from app.services import project_service
from app.permissions import require_role

router = APIRouter(prefix="/projects", tags=["projects"])


@router.get("")
async def get_projects():
    return await project_service.get_projects()


@router.post("", status_code=201, dependencies=[Depends(require_role("admin"))])
async def create_project(project: ProjectCreate):
    try:
        return await project_service.create_project(project)
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error))