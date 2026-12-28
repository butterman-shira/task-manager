from app.errors import ConflictError
from app.repositories import project_repository
from app.schemas.project import ProjectCreate


async def get_projects():
    return await project_repository.get_all()


async def create_project(project: ProjectCreate):
    if await project_repository.get_by_name(project.name):
        raise ConflictError("כבר קיים פרויקט בשם הזה")
    return await project_repository.add(project.name, project.description)