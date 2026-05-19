# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

`members-reader` is a Python library (no external dependencies) for loading, searching, filtering, and exporting member data from CSV files.

## Running / testing manually

```powershell
# Install in editable mode
pip install -e .

# Quick smoke test
python -c "from members_reader import load_members; m = load_members('members.csv'); print(m[0].full_name)"
```

## Structure

- `members_reader/` — installable package
  - `reader.py` — all logic: `Member` dataclass + `load_members`, `find_by_name`, `filter_by_gender`, `to_json`
  - `__init__.py` — re-exports the public API
- `members.csv` — sample data (columns: `id`, `first_name`, `last_name`, `email`, `gender`, `ip_address`)
- `pyproject.toml` — packaging metadata (setuptools, no external deps)
- `README.md` — full API reference and usage examples for end users
