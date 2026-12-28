import random
from datetime import datetime, timedelta, timezone

from app.database import get_connection
from app.security import hash_password

DEVELOPERS = [("dev_a", "מפתח א"), ("dev_b", "מפתח ב"), ("dev_c", "מפתח ג")]
STATUSES = ["open", "in_progress", "done", "closed"]
PRIORITIES = ["low", "medium", "high"]

conn = get_connection()
conn.execute(
    "DELETE FROM tasks WHERE project_id IN (SELECT id FROM projects WHERE name = ?)",
    "פרויקט הדגמה",
)
conn.execute("DELETE FROM projects WHERE name = ?", "פרויקט הדגמה")
conn.execute("DELETE FROM users WHERE username IN ('dev_a', 'dev_b', 'dev_c')")
project_id = conn.execute(
    "INSERT INTO projects (name) OUTPUT INSERTED.id VALUES (?)", "פרויקט הדגמה"
).fetchval()

password_hash = hash_password("shalom123")
developer_ids = [
    conn.execute(
        """INSERT INTO users (username, full_name, password_hash, role)
           OUTPUT INSERTED.id VALUES (?, ?, ?, 'developer')""",
        username,
        full_name,
        password_hash,
    ).fetchval()
    for username, full_name in DEVELOPERS
]

now = datetime.now(timezone.utc).replace(tzinfo=None)
for number in range(1, 61):
    status = random.choices(STATUSES, weights=[2, 2, 1, 5])[0]
    created_at = now - timedelta(days=random.randint(10, 60))
    closed_at = created_at + timedelta(hours=random.randint(2, 200))

    conn.execute(
        """INSERT INTO tasks
           (project_id, assignee_id, title, priority, status, created_at, closed_at)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        project_id,
        None if status == "open" else random.choice(developer_ids),
        f"משימת הדגמה {number}",
        random.choice(PRIORITIES),
        status,
        created_at,
        closed_at if status == "closed" else None,
    )

conn.commit()
conn.close()
print("60 demo tasks added")