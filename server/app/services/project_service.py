from app.errors import ConflictError, NotFoundError
from app.repositories import project_repository
from app.schemas.project import ProjectCreate


async def get_projects():
    return await project_repository.get_all()


async def get_project(project_id):
    project = await project_repository.get_by_id(project_id)
    if not project:
        raise NotFoundError("הפרויקט לא נמצא")
    return project


async def create_project(project: ProjectCreate):
    if await project_repository.get_by_name(project.name):
        raise ConflictError("כבר קיים פרויקט בשם הזה")
    return await project_repository.add(project.name, project.description)


async def set_project_closed(project_id, is_closed):
    await get_project(project_id)
    await project_repository.set_closed(project_id, is_closed)
    return await get_project(project_id)


async def delete_project(project_id):
    await get_project(project_id)
    await project_repository.delete(project_id)