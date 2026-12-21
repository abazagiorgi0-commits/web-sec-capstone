from dataclasses import dataclass

@dataclass(frozen=True)
class Record:
    id: int
    owner_id: int
    data: str

@dataclass(frozen=True)
class Actor:
    user_id: int
    role: str

def get_record_vulnerable(records: dict[int, Record], record_id: int) -> Record | None:
    return records.get(record_id)

def get_record_safe(records: dict[int, Record], actor: Actor, record_id: int) -> Record:
    record = records.get(record_id)
    if record is None:
        raise KeyError(f'Record {record_id} not found')
    if actor.role != 'admin' and record.owner_id != actor.user_id:
        raise PermissionError('Access denied')
    return record
