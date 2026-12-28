from app.config import DB_NAME
from app.database import get_connection

conn = get_connection("master")
conn.autocommit = True
conn.execute(f"IF DB_ID('{DB_NAME}') IS NULL CREATE DATABASE {DB_NAME}")
conn.close()

conn = get_connection()
conn.execute("""
    IF OBJECT_ID('projects') IS NULL
    CREATE TABLE projects (
        id INT IDENTITY(1,1) PRIMARY KEY,
        name NVARCHAR(100) NOT NULL UNIQUE,
        description NVARCHAR(1000) NOT NULL DEFAULT ''
    )
""")

conn.execute("""
    IF OBJECT_ID('users') IS NULL
    CREATE TABLE users (
        id INT IDENTITY(1,1) PRIMARY KEY,
        username NVARCHAR(30) NOT NULL UNIQUE,
        full_name NVARCHAR(80) NOT NULL,
        password_hash VARCHAR(100) NOT NULL,
        role VARCHAR(20) NOT NULL DEFAULT 'viewer'
            CHECK (role IN ('admin', 'developer', 'viewer'))
    )
""")

conn.execute("""
    IF OBJECT_ID('tasks') IS NULL
    CREATE TABLE tasks (
        id INT IDENTITY(1,1) PRIMARY KEY,
        project_id INT NOT NULL REFERENCES projects(id),
        assignee_id INT NULL REFERENCES users(id),
        title NVARCHAR(150) NOT NULL,
        description NVARCHAR(4000) NOT NULL DEFAULT '',
        priority VARCHAR(20) NOT NULL DEFAULT 'medium'
            CHECK (priority IN ('low', 'medium', 'high')),
        status VARCHAR(20) NOT NULL DEFAULT 'open'
            CHECK (status IN ('open', 'in_progress', 'done', 'closed')),
        due_date DATE NULL,
        created_at DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME(),
        closed_at DATETIME2 NULL
    )
""")

conn.execute("""
    IF OBJECT_ID('comments') IS NULL
    CREATE TABLE comments (
        id INT IDENTITY(1,1) PRIMARY KEY,
        task_id INT NOT NULL REFERENCES tasks(id),
        user_id INT NULL REFERENCES users(id),
        content NVARCHAR(2000) NOT NULL,
        created_at DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME()
    )
""")
conn.execute("""
    IF COL_LENGTH('projects', 'is_closed') IS NULL
    ALTER TABLE projects ADD is_closed BIT NOT NULL DEFAULT 0
""")
conn.commit()
conn.close()

print("המסד והטבלאות מוכנים")