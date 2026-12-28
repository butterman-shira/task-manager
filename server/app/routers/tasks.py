from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.permissions import require_role
from app.schemas.comment import CommentCreate
from app.schemas.task import TaskCreate, TaskFilters, TaskUpdate
from app.services import comment_service, task_service

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("")
async def get_tasks(filters: Annotated[TaskFilters, Query()]):
    return await task_service.get_tasks(filters)


@router.get("/my")
async def get_my_tasks(user: dict = Depends(require_role("developer"))):
    return await task_service.get_tasks(TaskFilters(assignee_id=int(user["sub"])))


@router.post("", status_code=201, dependencies=[Depends(require_role("admin"))])
async def create_task(task: TaskCreate):
    return await task_service.create_task(task)

@router.patch("/{task_id}/take")
async def take_task(task_id: int, user: dict = Depends(require_role("developer"))):
    return await task_service.take_task(task_id, int(user["sub"]))


@router.patch("/{task_id}/finish")
async def finish_task(task_id: int, user: dict = Depends(require_role("developer"))):
    return await task_service.finish_task(task_id, int(user["sub"]))


@router.patch("/{task_id}/approve", dependencies=[Depends(require_role("admin"))])
async def approve_task(task_id: int):
    return await task_service.approve_task(task_id)

@router.get("/{task_id}/comments")
async def get_comments(task_id: int):
    return await comment_service.get_comments(task_id)


@router.post("/{task_id}/comments", status_code=201)
async def add_comment(
    task_id: int,
    comment: CommentCreate,
    user: dict = Depends(require_role("developer", "admin")),
):
    return await comment_service.add_comment(task_id, int(user["sub"]), comment)

@router.put("/{task_id}", dependencies=[Depends(require_role("admin"))])
async def edit_task(task_id: int, task: TaskUpdate):
    return await task_service.edit_task(task_id, task)