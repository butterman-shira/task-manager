from app.database import open_connection

SELECT_TASKS = """
    SELECT t.id, t.title, t.description, t.priority, t.status,
           t.due_date, t.created_at, t.closed_at,
           t.project_id, p.name AS project_name,
           t.assignee_id, u.full_name AS assignee_name
    FROM tasks t
    JOIN projects p ON p.id = t.project_id
    LEFT JOIN users u ON u.id = t.assignee_id
"""


def to_dict(row):
    columns = [column[0] for column in row.cursor_description]
    return dict(zip(columns, row))


async def get_all():
    async with open_connection() as conn:
        cursor = await conn.execute(SELECT_TASKS)
        rows = await cursor.fetchall()
        return [to_dict(row) for row in rows]


async def get_by_id(task_id):
    async with open_connection() as conn:
        cursor = await conn.execute(SELECT_TASKS + " WHERE t.id = ?", task_id)
        row = await cursor.fetchone()
        return to_dict(row) if row else None


async def add(task):
    async with open_connection() as conn:
        cursor = await conn.execute(
            """INSERT INTO tasks (project_id, title, description, priority, due_date)
               OUTPUT INSERTED.id
               VALUES (?, ?, ?, ?, ?)""",
            task.project_id,
            task.title,
            task.description,
            task.priority,
            task.due_date,
        )
        row = await cursor.fetchone()
        await conn.commit()
    return await get_by_id(row.id)