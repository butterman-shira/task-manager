import os

os.environ["DB_NAME"] = "TaskManagerTest"

import pytest
from fastapi.testclient import TestClient

import create_tables
from app.config import DB_NAME
from app.database import get_connection
from app.main import app


@pytest.fixture
def client():
    assert DB_NAME == "TaskManagerTest"

    conn = get_connection("TaskManagerTest")
    for table in ["comments", "tasks", "users", "projects"]:
        conn.execute(f"DELETE FROM {table}")
    conn.commit()
    conn.close()
    return TestClient(app)