# Package Sorting Challenge

Robotic arm dispatcher that routes packages to the correct stack based on their volume and mass.

## Rules

| Condition | Stack |
|---|---|
| Not bulky and not heavy | `STANDARD` |
| Bulky **or** heavy (not both) | `SPECIAL` |
| Bulky **and** heavy | `REJECTED` |

- **Bulky**: volume >= 1,000,000 cm³, or any single dimension >= 150 cm
- **Heavy**: mass >= 20 kg

## Requirements

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

## Setup

```bash
# With uv (recommended)
uv sync

# With pip
pip install pytest pytest-cov hypothesis
```

## Running the tests

```bash
# With uv
uv run pytest

# With pip / activated venv
pytest
```

Expected output: **60 tests passed**, 100% branch coverage.

## Using the CLI

```bash
# sort <width> <height> <length> <mass>  (cm, cm, cm, kg)
uv run package-sort 10 10 10 5      # STANDARD
uv run package-sort 100 100 100 5   # SPECIAL  (bulky by volume)
uv run package-sort 150 10 10 20    # REJECTED (bulky by dimension + heavy)

# Or run the module directly
python package_sort.py 10 10 10 5
```

## Files

| File | Purpose |
|---|---|
| `package_sort.py` | Implementation + CLI entry point |
| `test_package_sort.py` | Full test suite (unit, boundary, property-based) |
| `pyproject.toml` | Project metadata and pytest/coverage config |
