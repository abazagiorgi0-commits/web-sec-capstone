import sqlite3


def init_db():
    conn = sqlite3.connect(':memory:')
    cur = conn.cursor()
    cur.execute('CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, role TEXT)')
    cur.executemany(
        'INSERT INTO users (username, role) VALUES (?, ?)',
        [('alice', 'user'), ('admin', 'admin')],
    )
    conn.commit()
    return conn


def find_user_safe(conn, username: str):
    cur = conn.cursor()
    cur.execute('SELECT id, username, role FROM users WHERE username = ?', (username,))
    return cur.fetchall()
