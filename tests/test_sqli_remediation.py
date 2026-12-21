import pytest
from remediation.safe_query import lookup_user


def test_normal_lookup():
    assert lookup_user("alice") == [("alice",)]


@pytest.mark.parametrize(
    "payload",
    [
        "' OR '1'='1",
        "' OR 1=1--",
        "admin' --",
        "' UNION SELECT 1,2--",
        "",
    ],
)
def test_sqli_payload_blocked(payload):
    assert lookup_user(payload) == []