from app.errors import ConflictError, NotFoundError
from app.repositories import project_repository, task_repository
from app.schemas.task import TaskCreate, TaskFilters, TaskUpdate
async def get_tasks(filters: TaskFilters):
    return await task_repository.get_all(filters.model_dump())

async def create_task(task: TaskCreate):
    if not await project_repository.get_by_id(task.project_id):
        raise NotFoundError("הפרויקט לא נמצא")
    return await task_repository.add(task)

async def get_task(task_id):
    task = await task_repository.get_by_id(task_id)
    if not task:
        raise NotFoundError("המשימה לא נמצאה")
    return task


async def take_task(task_id, user_id):
    await get_task(task_id)
    if not await task_repository.take(task_id, user_id):
        raise ConflictError("אפשר לקחת רק משימה פתוחה")
    return await get_task(task_id)


async def finish_task(task_id, user_id):
    await get_task(task_id)
    if not await task_repository.finish(task_id, user_id):
        raise ConflictError("אפשר לסיים רק משימה שנמצאת בעבודה אצלך")
    return await get_task(task_id)


async def approve_task(task_id):
    await get_task(task_id)
    if not await task_repository.approve(task_id):
        raise ConflictError("אפשר לאשר רק משימה שהסתיימה")
    return await get_task(task_id)

async def edit_task(task_id, task: TaskUpdate):
    await get_task(task_id)
    if not await task_repository.edit(task_id, task):
        raise ConflictError("אפשר לערוך רק משימה שעוד לא הסתיימה")
    return await get_task(task_id)