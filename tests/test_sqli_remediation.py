"""
Automated tests for the SQL Injection remediation module.

Confirms the three things the assignment asks for:
  1. the vulnerable code is actually exploitable,
  2. the fixed code blocks the same attack,
  3. legitimate functionality still works.
"""

import pytest

from remediation.safe_query import init_db, find_user_safe, find_user_unsafe


SQLI_PAYLOADS = [
    "' OR '1'='1",
    "' OR 1=1 --",
    "admin' --",
    "' UNION SELECT 1,2,3 --",
    "'; DROP TABLE users; --",
    "",
]


def test_normal_lookup():
    """Legitimate functionality: a real username returns the right row."""
    conn = init_db()
    try:
        assert find_user_safe(conn, "alice") == [(1, "alice", "user")]
        assert find_user_safe(conn, "admin") == [(2, "admin", "admin")]
    finally:
        conn.close()


def test_vulnerable_allows_sqli():
    """The unsafe query is exploitable: a boolean injection leaks every row."""
    conn = init_db()
    try:
        rows = find_user_unsafe(conn, "' OR '1'='1")
        assert len(rows) >= 2  # injection returned all users, not just one
    finally:
        conn.close()


@pytest.mark.parametrize("payload", SQLI_PAYLOADS)
def test_sqli_payload_blocked(payload):
    """The fixed query treats every payload as plain data, so nothing leaks."""
    conn = init_db()
    try:
        assert find_user_safe(conn, payload) == []
    finally:
        conn.close()
