from app.database import open_connection
from app.repositories.task_repository import to_dict


async def get_by_task(task_id):
    async with open_connection() as conn:
        cursor = await conn.execute(
            """SELECT c.id, c.content, c.created_at, u.full_name AS author_name
               FROM comments c
               LEFT JOIN users u ON u.id = c.user_id
               WHERE c.task_id = ?
               ORDER BY c.id""",
            task_id,
        )
        rows = await cursor.fetchall()
        return [to_dict(row) for row in rows]


async def add(task_id, user_id, content):
    async with open_connection() as conn:
        await conn.execute(
            "INSERT INTO comments (task_id, user_id, content) VALUES (?, ?, ?)",
            task_id,
            user_id,
            content,
        )
        await conn.commit()