from app.database import open_connection


def to_dict(row):
    return {"id": row.id, "name": row.name, "description": row.description}


async def get_all():
    async with open_connection() as conn:
        cursor = await conn.execute("SELECT id, name, description FROM projects")
        rows = await cursor.fetchall()
        return [to_dict(row) for row in rows]


async def get_by_name(name):
    async with open_connection() as conn:
        cursor = await conn.execute(
            "SELECT id, name, description FROM projects WHERE name = ?", name
        )
        row = await cursor.fetchone()
        return to_dict(row) if row else None


async def get_by_id(project_id):
    async with open_connection() as conn:
        cursor = await conn.execute(
            "SELECT id, name, description FROM projects WHERE id = ?", project_id
        )
        row = await cursor.fetchone()
        return to_dict(row) if row else None


async def add(name, description):
    async with open_connection() as conn:
        cursor = await conn.execute(
            """INSERT INTO projects (name, description)
               OUTPUT INSERTED.id, INSERTED.name, INSERTED.description
               VALUES (?, ?)""",
            name,
            description,
        )
        row = await cursor.fetchone()
        await conn.commit()
        return to_dict(row)