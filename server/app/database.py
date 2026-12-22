import pyodbc
import aioodbc

CONNECTION_STRING = (
    r"DRIVER={ODBC Driver 17 for SQL Server};"
    r"SERVER=(localdb)\MSSQLLocalDB;"
    r"Trusted_Connection=yes;"
)


def get_connection(database="TaskManager"):
    return pyodbc.connect(CONNECTION_STRING + f"DATABASE={database};")


def open_connection():
    return aioodbc.connect(dsn=CONNECTION_STRING + "DATABASE=TaskManager;")