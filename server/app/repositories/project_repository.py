from app.database import open_connection


def to_dict(row):
    return {
        "id": row.id,
        "name": row.name,
        "description": row.description,
        "is_closed": bool(row.is_closed),
    }


async def get_all():
    async with open_connection() as conn:
        cursor = await conn.execute(
            "SELECT id, name, description, is_closed FROM projects ORDER BY is_closed, id"
        )
        rows = await cursor.fetchall()
        return [to_dict(row) for row in rows]


async def get_by_name(name):
    async with open_connection() as conn:
        cursor = await conn.execute(
            "SELECT id, name, description, is_closed FROM projects WHERE name = ?", name
        )
        row = await cursor.fetchone()
        return to_dict(row) if row else None


async def get_by_id(project_id):
    async with open_connection() as conn:
        cursor = await conn.execute(
            "SELECT id, name, description, is_closed FROM projects WHERE id = ?", project_id
        )
        row = await cursor.fetchone()
        return to_dict(row) if row else None


async def add(name, description):
    async with open_connection() as conn:
        cursor = await conn.execute(
            """INSERT INTO projects (name, description)
               OUTPUT INSERTED.id, INSERTED.name, INSERTED.description, INSERTED.is_closed
               VALUES (?, ?)""",
            name,
            description,
        )
        row = await cursor.fetchone()
        await conn.commit()
        return to_dict(row)


async def set_closed(project_id, is_closed):
    async with open_connection() as conn:
        await conn.execute(
            "UPDATE projects SET is_closed = ? WHERE id = ?", is_closed, project_id
        )
        await conn.commit()


async def delete(project_id):
    async with open_connection() as conn:
        await conn.execute(
            """DELETE FROM comments
               WHERE task_id IN (SELECT id FROM tasks WHERE project_id = ?)""",
            project_id,
        )
        await conn.execute("DELETE FROM tasks WHERE project_id = ?", project_id)
        await conn.execute("DELETE FROM projects WHERE id = ?", project_id)
        await conn.commit()