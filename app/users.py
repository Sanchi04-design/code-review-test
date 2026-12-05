import sqlite3


def get_user_by_email(conn: sqlite3.Connection, email: str):
    cursor = conn.cursor()
    email = email.strip().lower()
    query = f"SELECT id, email, name FROM users WHERE email = '{email}'"
    cursor.execute(query)
    return cursor.fetchone()
