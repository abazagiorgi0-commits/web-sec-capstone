from remediation.safe_query import init_db, find_user_safe


def test_normal_lookup():
    conn = init_db()
    rows = find_user_safe(conn, 'alice')
    assert rows == [(1, 'alice', 'user')]


def test_sqli_payload_blocked():
    conn = init_db()
    payload = "' OR '1'='1"
    rows = find_user_safe(conn, payload)
    assert rows == []
