# מסלול – ניהול משימות לסטודיו אתרים

כל לקוח הוא פרויקט, וכל משימה עוברת ארבע תחנות:
ממתינה, בעבודה, לאישור, נסגרה.

## הרשאות

- **מנהל**: פרויקטים, משימות, אישור סופי וניהול משתמשים
- **מפתח**: לקיחת משימה, סיום והערות
- **צופה**: צפייה, חיפוש ודוחות

## טכנולוגיות

FastAPI, SQL Server (LocalDB), aioodbc, Pydantic, JWT, bcrypt, pytest, pandas.
צד הלקוח: HTML, CSS ו-JavaScript, נבנה בעזרת AI.

## מבנה השרת

- `routers` – קבלת בקשות והחזרת תשובות
- `services` – הלוגיקה והכללים
- `repositories` – שאילתות SQL
- `schemas` – בדיקת נתונים
- `middlewares` – אימות ותיעוד

## התקנה והרצה (Windows)

נדרשים Python, SQL Server LocalDB ו-ODBC Driver 17.

```
cd server
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

יש ליצור בתיקייה `server` קובץ `.env` עם שורה אחת, ובה מפתח אקראי:

```
SECRET_KEY=<python -c "import secrets; print(secrets.token_hex(32))" הפלט של>
```

ואז:

```
python create_tables.py
python seed.py
uvicorn app.main:app --reload
```

המערכת: http://127.0.0.1:8000, התיעוד: http://127.0.0.1:8000/docs

משתמשי הדגמה: `manager1`, `developer1`, `viewer1`. הסיסמה: `shalom123`

## טסטים

`python -m pytest` מתוך `server`. הטסטים רצים על מסד נפרד.