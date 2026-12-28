from app.database import open_connection


async def count_by_status():
    async with open_connection() as conn:
        cursor = await conn.execute(
            "SELECT status, COUNT(*) AS total FROM tasks GROUP BY status"
        )
        rows = await cursor.fetchall()
        return {row.status: row.total for row in rows}


async def average_close_hours():
    async with open_connection() as conn:
        cursor = await conn.execute(
            """SELECT AVG(DATEDIFF(SECOND, created_at, closed_at) / 3600.0) AS hours
               FROM tasks
               WHERE closed_at IS NOT NULL"""
        )
        row = await cursor.fetchone()
        return round(float(row.hours), 2) if row.hours is not None else None