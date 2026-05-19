# members-reader

A lightweight Python library to load, search, filter, and export member data from CSV files.

## Requirements

- Python 3.7+
- No external dependencies (standard library only)

## Installation

### From GitHub

```bash
pip install git+https://github.com/<your-username>/members-reader.git
```

### Local development

```bash
git clone https://github.com/<your-username>/members-reader.git
cd members-reader
pip install -e .
```

## CSV format

The input CSV must have the following columns:

| Column | Description |
|---|---|
| `id` | Unique identifier |
| `first_name` | First name |
| `last_name` | Last name |
| `email` | Email address |
| `gender` | Gender (e.g. `Male`, `Female`) |
| `ip_address` | IP address |

A sample file `members.csv` is included in this repository.

## Usage

### Load members

```python
from members_reader import load_members

members = load_members("members.csv")
print(members[0].full_name)   # "Aili Dufton"
print(members[0].email)       # "adufton0@1688.com"
```

### Search by name

```python
from members_reader import load_members, find_by_name

members = load_members("members.csv")
results = find_by_name(members, "ali")   # partial, case-insensitive
for m in results:
    print(m.full_name)
```

### Filter by gender

```python
from members_reader import load_members, filter_by_gender

members = load_members("members.csv")
women = filter_by_gender(members, "Female")
print(f"{len(women)} female members found")
```

### Export to JSON

```python
from members_reader import load_members, to_json

members = load_members("members.csv")
json_str = to_json(members)
print(json_str)
```

### Combine operations

```python
from members_reader import load_members, filter_by_gender, to_json

members = load_members("members.csv")
male_members = filter_by_gender(members, "Male")
print(to_json(male_members))
```

## API reference

| Function | Signature | Description |
|---|---|---|
| `load_members` | `(filepath: str) -> List[Member]` | Read a CSV file and return a list of `Member` objects |
| `find_by_name` | `(members, name: str) -> List[Member]` | Case-insensitive partial match on first or last name |
| `filter_by_gender` | `(members, gender: str) -> List[Member]` | Exact match on gender (case-insensitive) |
| `to_json` | `(members, indent: int = 2) -> str` | Serialize members to a JSON string |

### `Member` dataclass

```python
@dataclass
class Member:
    id: str
    first_name: str
    last_name: str
    email: str
    gender: str
    ip_address: str

    @property
    def full_name(self) -> str: ...
```

## License

MIT
