import sqlite3

from app.users import get_user_by_email


def make_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT, name TEXT)")
    conn.executemany(
        "INSERT INTO users (email, name) VALUES (?, ?)",
        [("alice@example.com", "Alice"), ("bob@example.com", "Bob")],
    )
    return conn


def test_finds_user():
    conn = make_db()
    assert get_user_by_email(conn, "alice@example.com")[2] == "Alice"


def test_quote_in_email_does_not_leak_users():
    conn = make_db()
    assert get_user_by_email(conn, "x' OR '1'='1") is None
