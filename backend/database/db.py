import sqlite3

# Connect to database (creates file if not exists)
def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn