from fastapi import FastAPI
from db.connection import get_connection

app = FastAPI()

@app.get("/users")
def get_users():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()

    columns = [desc[0] for desc in cursor.description]

    result = [dict(zip(columns, row)) for row in rows]

    conn.close()
    return result


@app.get("/metrics/company")
def get_company_metrics():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT company, COUNT(*) as total
        FROM users
        GROUP BY company
        ORDER BY total DESC
    """)

    rows = cursor.fetchall()

    conn.close()
    return [{"company": r[0], "total": r[1]} for r in rows]