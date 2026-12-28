from app.errors import NotFoundError
from app.repositories import project_repository, task_repository
from app.schemas.task import TaskCreate


async def get_tasks():
    return await task_repository.get_all()


async def create_task(task: TaskCreate):
    if not await project_repository.get_by_id(task.project_id):
        raise NotFoundError("הפרויקט לא נמצא")
    return await task_repository.add(task)