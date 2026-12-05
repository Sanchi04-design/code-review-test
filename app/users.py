import sqlite3


def get_user_by_email(conn: sqlite3.Connection, email: str):
    cursor = conn.cursor()
    cursor.execute("SELECT id, email, name FROM users WHERE email = ?", (email,))
    return cursor.fetchone()
