from db.connection import get_connection

def load_data(df):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT,
            name TEXT,
            email TEXT,
            company TEXT
        )
    """)

    cursor.execute("DELETE FROM users")

    for _, row in df.iterrows():
        cursor.execute(
            "INSERT INTO users (id, name, email, company) VALUES (%s, %s, %s, %s)",
            (row['id'], row['name'], row['email'], row['company'])
        )

    conn.commit()
    cursor.close()
    conn.close()