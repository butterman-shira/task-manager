from fastapi import APIRouter

from app.schemas.project import ProjectCreate

router = APIRouter(prefix="/projects", tags=["projects"])

projects = []


@router.get("")
def get_projects():
    return projects


@router.post("", status_code=201)
def create_project(project: ProjectCreate):
    new_project = {"id": len(projects) + 1, **project.model_dump()}
    projects.append(new_project)
    return new_project