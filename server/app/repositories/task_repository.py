from app.database import open_connection

SELECT_TASKS = """
    SELECT t.id, t.title, t.description, t.priority, t.status,
           t.due_date, t.created_at, t.closed_at,
           t.project_id, p.name AS project_name, p.is_closed AS project_closed,
           t.assignee_id, u.full_name AS assignee_name
    FROM tasks t
    JOIN projects p ON p.id = t.project_id
    LEFT JOIN users u ON u.id = t.assignee_id
"""


def to_dict(row):
    columns = [column[0] for column in row.cursor_description]
    return dict(zip(columns, row))


FILTERS = {
    "title": ("t.title LIKE ?", lambda value: f"%{value}%"),
    "status": ("t.status = ?", lambda value: value),
    "priority": ("t.priority = ?", lambda value: value),
    "assignee_id": ("t.assignee_id = ?", lambda value: value),
}


async def get_all(filters):
    active = {name: value for name, value in filters.items() if value is not None}
    conditions = [FILTERS[name][0] for name in active]
    params = [FILTERS[name][1](value) for name, value in active.items()]
    where = " WHERE " + " AND ".join(conditions) if conditions else ""

    async with open_connection() as conn:
        cursor = await conn.execute(SELECT_TASKS + where, *params)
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


async def update(sql, *params):
    async with open_connection() as conn:
        cursor = await conn.execute(sql, *params)
        await conn.commit()
        return cursor.rowcount == 1


async def take(task_id, user_id):
    return await update(
        """UPDATE tasks SET status = 'in_progress', assignee_id = ?
           WHERE id = ? AND status = 'open'""",
        user_id,
        task_id,
    )


async def finish(task_id, user_id):
    return await update(
        """UPDATE tasks SET status = 'done'
           WHERE id = ? AND assignee_id = ? AND status = 'in_progress'""",
        task_id,
        user_id,
    )


async def approve(task_id):
    return await update(
        """UPDATE tasks SET status = 'closed', closed_at = SYSUTCDATETIME()
           WHERE id = ? AND status = 'done'""",
        task_id,
    )

async def edit(task_id, task):
    return await update(
        """UPDATE tasks SET title = ?, description = ?, priority = ?, due_date = ?
           WHERE id = ? AND status <> 'done' AND status <> 'closed'""",
        task.title,
        task.description,
        task.priority,
        task.due_date,
        task_id,
    )