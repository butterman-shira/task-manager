import aioodbc
import pyodbc

from app.config import DB_NAME

CONNECTION_STRING = (
    r"DRIVER={ODBC Driver 17 for SQL Server};"
    r"SERVER=(localdb)\MSSQLLocalDB;"
    r"Trusted_Connection=yes;"
    r"MARS_Connection=yes;"
)


def get_connection(database=DB_NAME):
    return pyodbc.connect(CONNECTION_STRING + f"DATABASE={database};")


def open_connection():
    return aioodbc.connect(dsn=CONNECTION_STRING + f"DATABASE={DB_NAME};")