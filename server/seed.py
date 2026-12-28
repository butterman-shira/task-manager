"""נתוני הדגמה: סטודיו שבונה אתרים לעסקים. אפשר להריץ שוב, הנתונים הקודמים מוחלפים."""
import random
from datetime import datetime, timedelta, timezone

from app.database import get_connection
from app.security import hash_password

random.seed(7)  # אותן הגרלות בכל הרצה, כדי שהמספרים בפרזנטציה לא ישתנו

DEVELOPERS = [("dev_a", "דוד כהן"), ("dev_b", "יוסף לוי"), ("dev_c", "משה פרידמן")]
PROJECTS = [
    ("אתר למאפיית השכונה", "אתר תדמית עם תפריט והזמנת עוגות", False),
    ("חנות ספרים אונליין", "קטלוג, סל קניות ומשלוחים", False),
    ("אתר למשרד רואי חשבון", "אתר תדמית וטופס פנייה ללקוחות", False),
    ("מערכת תורים למספרה", "קביעת תורים ותזכורות", False),
    ("אתר לחברת הסעות", "הלקוח ביטל את החוזה באמצע העבודה", True),
]
TASKS = [
    ("אפיון עם הלקוח", "פגישה, רשימת דרישות ואישור בכתב"),
    ("עיצוב דף הבית", "שתי הצעות עיצוב לבחירת הלקוח"),
    ("התאמה לטלפון נייד", "בדיקה בשלושה גדלים של מסך"),
    ("טופס יצירת קשר", "כולל בדיקת שדות ושליחה למייל"),
    ("הקמת מסד הנתונים", "טבלאות, קשרים ונתונים ראשונים"),
    ("כתיבת דף אודות", "הטקסט מתקבל מהלקוח"),
    ("העלאת תמונות", "הקטנת קבצים והוספת תיאור לכל תמונה"),
    ("בדיקת מהירות", "הדף צריך להיטען תוך שלוש שניות"),
    ("תיקון קישורים שבורים", "מעבר על כל דפי האתר"),
    ("הצהרת נגישות", "בדיקה לפי התקן ופרסום ההצהרה"),
    ("הדרכה ללקוח", "איך מעדכנים תוכן באתר"),
    ("העלאה לאוויר", "חיבור הדומיין ובדיקה אחרונה"),
]
COMMENTS = ["הלקוח ביקש שינוי קטן, מטפל בזה", "מחכה לתמונות מהלקוח", "סיימתי חצי, ממשיך מחר"]
STATUSES = ["open", "in_progress", "done", "closed"]
PRIORITIES = ["low", "medium", "high"]


def delete_old_data(conn):
    names = [name for name, _, _ in PROJECTS] + ["פרויקט הדגמה"]
    for name in names:
        row = conn.execute("SELECT id FROM projects WHERE name = ?", name).fetchone()
        if row:
            conn.execute(
                "DELETE FROM comments WHERE task_id IN (SELECT id FROM tasks WHERE project_id = ?)",
                row.id,
            )
            conn.execute("DELETE FROM tasks WHERE project_id = ?", row.id)
            conn.execute("DELETE FROM projects WHERE id = ?", row.id)

    for username, _ in DEVELOPERS:
        row = conn.execute("SELECT id FROM users WHERE username = ?", username).fetchone()
        if row:
            conn.execute("UPDATE tasks SET assignee_id = NULL WHERE assignee_id = ?", row.id)
            conn.execute("UPDATE comments SET user_id = NULL WHERE user_id = ?", row.id)
            conn.execute("DELETE FROM users WHERE id = ?", row.id)


def add_developers(conn):
    password_hash = hash_password("shalom123")
    return [
        conn.execute(
            """INSERT INTO users (username, full_name, password_hash, role)
               OUTPUT INSERTED.id VALUES (?, ?, ?, 'developer')""",
            username,
            full_name,
            password_hash,
        ).fetchval()
        for username, full_name in DEVELOPERS
    ]


def add_task(conn, project_id, title, description, developer_ids):
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    status = random.choices(STATUSES, weights=[3, 2, 1, 5])[0]
    developer_id = None if status == "open" else random.choice(developer_ids)
    created_at = now - timedelta(days=random.randint(10, 60))
    closed_at = created_at + timedelta(hours=random.randint(2, 200))
    due_date = (now + timedelta(days=random.randint(-2, 30))).date()

    task_id = conn.execute(
        """INSERT INTO tasks
           (project_id, assignee_id, title, description, priority, status,
            due_date, created_at, closed_at)
           OUTPUT INSERTED.id
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        project_id,
        developer_id,
        title,
        description,
        random.choice(PRIORITIES),
        status,
        due_date,
        created_at,
        closed_at if status == "closed" else None,
    ).fetchval()

    if status == "in_progress":
        conn.execute(
            "INSERT INTO comments (task_id, user_id, content) VALUES (?, ?, ?)",
            task_id,
            developer_id,
            random.choice(COMMENTS),
        )


conn = get_connection()
delete_old_data(conn)
developer_ids = add_developers(conn)
for name, project_description, is_closed in PROJECTS:
    project_id = conn.execute(
        """INSERT INTO projects (name, description, is_closed)
           OUTPUT INSERTED.id VALUES (?, ?, ?)""",
        name,
        project_description,
        is_closed,
    ).fetchval()
    for title, description in TASKS:
        add_task(conn, project_id, title, description, developer_ids)
for username, full_name, role in [
    ("manager1", "מנהל המערכת", "admin"),
    ("developer1", "מפתח לדוגמה", "developer"),
    ("viewer1", "מזכירות", "viewer"),
]:
    if not conn.execute("SELECT id FROM users WHERE username = ?", username).fetchone():
        conn.execute(
            "INSERT INTO users (username, full_name, password_hash, role) VALUES (?, ?, ?, ?)",
            username,
            full_name,
            hash_password("shalom123"),
            role,
        )
conn.commit()
conn.close()
print("60 demo tasks added")