import pytest
from remediation.access_control import Actor, Record, get_record_safe, get_record_vulnerable

RECORDS = {
    1: Record(id=1, owner_id=10, data='alice-secret'),
    2: Record(id=2, owner_id=20, data='bob-secret'),
}

def test_vulnerable_allows_idor():
    attacker = Actor(user_id=10, role='user')
    rec = get_record_vulnerable(RECORDS, 2)
    assert attacker.user_id != rec.owner_id
    assert rec.data == 'bob-secret'

def test_safe_blocks_idor():
    attacker = Actor(user_id=10, role='user')
    with pytest.raises(PermissionError):
        get_record_safe(RECORDS, attacker, 2)

def test_safe_allows_owner_and_admin():
    owner = Actor(user_id=10, role='user')
    admin = Actor(user_id=99, role='admin')
    assert get_record_safe(RECORDS, owner, 1).data == 'alice-secret'
    assert get_record_safe(RECORDS, admin, 2).data == 'bob-secret'
