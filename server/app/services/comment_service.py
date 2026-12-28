from app.repositories import comment_repository
from app.schemas.comment import CommentCreate
from app.services import task_service


async def get_comments(task_id):
    await task_service.get_task(task_id)
    return await comment_repository.get_by_task(task_id)


async def add_comment(task_id, user_id, comment: CommentCreate):
    await task_service.get_task(task_id)
    await comment_repository.add(task_id, user_id, comment.content)
    return await comment_repository.get_by_task(task_id)