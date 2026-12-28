from app.database import open_connection


def to_dict(row):
    return {
        "id": row.id,
        "username": row.username,
        "full_name": row.full_name,
        "role": row.role,
    }


async def get_all():
    async with open_connection() as conn:
        cursor = await conn.execute("SELECT id, username, full_name, role FROM users")
        rows = await cursor.fetchall()
        return [to_dict(row) for row in rows]


async def get_by_username(username):
    async with open_connection() as conn:
        cursor = await conn.execute(
            "SELECT id, username, full_name, role FROM users WHERE username = ?", username
        )
        row = await cursor.fetchone()
        return to_dict(row) if row else None


async def add(username, full_name, password_hash, role):
    async with open_connection() as conn:
        cursor = await conn.execute(
            """INSERT INTO users (username, full_name, password_hash, role)
               OUTPUT INSERTED.id, INSERTED.username, INSERTED.full_name, INSERTED.role
               VALUES (?, ?, ?, ?)""",
            username,
            full_name,
            password_hash,
            role,
        )
        row = await cursor.fetchone()
        await conn.commit()
        return to_dict(row)

async def get_password_hash(username):
    async with open_connection() as conn:
        cursor = await conn.execute(
            "SELECT password_hash FROM users WHERE username = ?", username
        )
        row = await cursor.fetchone()
        return row.password_hash if row else None


async def update(user_id, full_name, role):
    async with open_connection() as conn:
        cursor = await conn.execute(
            "UPDATE users SET full_name = ?, role = ? WHERE id = ?",
            full_name,
            role,
            user_id,
        )
        await conn.commit()
        return cursor.rowcount == 1


async def delete(user_id):
    async with open_connection() as conn:
        await conn.execute(
            """UPDATE tasks SET status = 'open'
               WHERE assignee_id = ? AND status = 'in_progress'""",
            user_id,
        )
        await conn.execute(
            "UPDATE tasks SET assignee_id = NULL WHERE assignee_id = ?", user_id
        )
        await conn.execute(
            "UPDATE comments SET user_id = NULL WHERE user_id = ?", user_id
        )
        cursor = await conn.execute("DELETE FROM users WHERE id = ?", user_id)
        await conn.commit()
        return cursor.rowcount == 1