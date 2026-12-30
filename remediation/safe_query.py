"""
SQL Injection — remediation module.

Shows an unsafe (vulnerable) query built by string concatenation
and a safe (fixed) query using parameterization. Used by the
automated tests in tests/test_sqli_remediation.py.
"""

import sqlite3


def init_db():
    """Create an in-memory SQLite database with a small users table."""
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute(
        "CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, role TEXT)"
    )
    cur.executemany(
        "INSERT INTO users (id, username, role) VALUES (?, ?, ?)",
        [
            (1, "alice", "user"),
            (2, "admin", "admin"),
        ],
    )
    conn.commit()
    return conn


def find_user_unsafe(conn, username):
    """VULNERABLE: builds SQL by string concatenation, so input becomes code."""
    query = "SELECT id, username, role FROM users WHERE username = '" + username + "'"
    cur = conn.cursor()
    cur.execute(query)
    return cur.fetchall()


def find_user_safe(conn, username):
    """FIXED: parameterized query — input is treated as data, never as code."""
    cur = conn.cursor()
    cur.execute(
        "SELECT id, username, role FROM users WHERE username = ?",
        (username,),
    )
    return cur.fetchall()
