import pytest
from remediation.safe_query import find_user_safe, init_db


def test_normal_lookup():
    conn = init_db()
    try:
        assert find_user_safe(conn, "alice") == [(1, "alice", "user")]
        assert find_user_safe(conn, "admin") == [(2, "admin", "admin")]
    finally:
        conn.close()


@pytest.mark.parametrize(
    "payload",
    [
        "' OR '1'='1",
        "' OR 1=1--",
        "admin' --",
        "' UNION SELECT 1,2,3--",
        "",
    ],
)
def test_sqli_payload_blocked(payload):
    conn = init_db()
    try:
        assert find_user_safe(conn, payload) == []
    finally:
        conn.close()