import csv
import json
from dataclasses import dataclass, asdict
from typing import List


@dataclass
class Member:
    id: str
    first_name: str
    last_name: str
    email: str
    gender: str
    ip_address: str

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"


def load_members(filepath: str) -> List[Member]:
    """Load members from a CSV file."""
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return [Member(**row) for row in reader]


def find_by_name(members: List[Member], name: str) -> List[Member]:
    """Search members by first or last name (case-insensitive, partial match)."""
    query = name.lower()
    return [
        m for m in members
        if query in m.first_name.lower() or query in m.last_name.lower()
    ]


def filter_by_gender(members: List[Member], gender: str) -> List[Member]:
    """Filter members by gender (case-insensitive)."""
    return [m for m in members if m.gender.lower() == gender.lower()]


def to_json(members: List[Member], indent: int = 2) -> str:
    """Serialize a list of members to a JSON string."""
    return json.dumps([asdict(m) for m in members], indent=indent)
