from db import get_db_connection

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT,
        platform TEXT,
        location TEXT,
        weekly_income INTEGER
    )
    """)

    conn.commit()
    conn.close()

# Run this file directly to create DB
if __name__ == "__main__":
    init_db()
    print("Database initialized ✅")