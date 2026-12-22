from app.database import get_connection

conn = get_connection("master")
conn.autocommit = True
conn.execute("IF DB_ID('TaskManager') IS NULL CREATE DATABASE TaskManager")
conn.close()

conn = get_connection()
conn.execute("""
    IF OBJECT_ID('projects') IS NULL
    CREATE TABLE projects (
        id INT IDENTITY(1,1) Primary Key,
        name NVARCHAR(100) NOT NULL UNIQUE,
        description NVARCHAR(1000) NOT NULL DEFAULT ''
    )
""")
conn.commit()
conn.close()

print("המסד והטבלה מוכנים")