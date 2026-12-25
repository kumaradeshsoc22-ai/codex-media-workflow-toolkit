"""Pure functions for shoot scheduling and checklist generation."""
from datetime import datetime, timedelta


def make_checklist(template_name: str, template_items: list[str], custom_items: list[str] | None = None) -> list[dict]:
    items = list(template_items) + [x.strip() for x in (custom_items or []) if x.strip()]
    return [{"category": template_name, "task": item, "done": False} for item in items]


def build_schedule(start: datetime, end: datetime, blocks: list[dict]) -> list[dict]:
    """Lay blocks consecutively between start/end and flag overflow."""
    if end <= start:
        raise ValueError("Wrap time must be later than call time")
    cursor = start
    result = []
    for block in blocks:
        minutes = int(block["minutes"])
        if minutes <= 0:
            raise ValueError("Block durations must be greater than zero")
        finish = cursor + timedelta(minutes=minutes)
        result.append({**block, "start": cursor, "end": finish, "overrun": finish > end})
        cursor = finish
    return result
