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

@router.patch("/{project_id}/close", dependencies=[Depends(require_role("admin"))])
async def close_project(project_id: int):
    return await project_service.set_project_closed(project_id, True)


@router.patch("/{project_id}/reopen", dependencies=[Depends(require_role("admin"))])
async def reopen_project(project_id: int):
    return await project_service.set_project_closed(project_id, False)


@router.delete(
    "/{project_id}", status_code=204, dependencies=[Depends(require_role("admin"))]
)
async def delete_project(project_id: int):
    await project_service.delete_project(project_id)