from contextlib import closing

from app.database import get_connection


def to_dict(row):
    return {"id": row.id, "name": row.name, "description": row.description}


def get_all():
    with closing(get_connection()) as conn:
        rows = conn.execute("SELECT id, name, description FROM projects").fetchall()
        return [to_dict(row) for row in rows]


def get_by_name(name):
    with closing(get_connection()) as conn:
        row = conn.execute(
            "SELECT id, name, description FROM projects WHERE name = ?", name
        ).fetchone()
        return to_dict(row) if row else None


def add(name, description):
    with closing(get_connection()) as conn:
        row = conn.execute(
            """INSERT INTO projects (name, description)
               OUTPUT INSERTED.id, INSERTED.name, INSERTED.description
               VALUES (?, ?)""",
            name,
            description,
        ).fetchone()
        conn.commit()
        return to_dict(row)