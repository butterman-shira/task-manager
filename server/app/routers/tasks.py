from fastapi import APIRouter, Depends, HTTPException

from app.permissions import require_role
from app.schemas.task import TaskCreate
from app.services import task_service

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("")
async def get_tasks():
    return await task_service.get_tasks()


@router.post("", status_code=201, dependencies=[Depends(require_role("admin"))])
async def create_task(task: TaskCreate):
    try:
        return await task_service.create_task(task)
    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error))