from fastapi import APIRouter, HTTPException

from app.schemas.project import ProjectCreate
from app.services import project_service

router = APIRouter(prefix="/projects", tags=["projects"])


@router.get("")
def get_projects():
    return project_service.get_projects()


@router.post("", status_code=201)
def create_project(project: ProjectCreate):
    try:
        return project_service.create_project(project)
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error))