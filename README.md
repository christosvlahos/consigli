# consigli

A solution to tech assessment for consigli.ai. The tasks where
- Write a report about how to use Mathematical and ML methods to optimally arrange components in a technical room. The report is in `TechnicalRoomOptimisation.pdf`
- Write a data representation of a building comprising of floors and rooms. The implementation lives under `src/building` and unit tests are under `tests/`.

## Layout

- `src/building/` — modules: `building.py`, `floor.py`, `room.py`
- `tests/` — pytest unit tests for the package

## Requirements

- Python 3.8+
- pytest (for running the tests)

## Quick start (macOS / zsh)

Create a virtual environment, install test dependencies, and run tests:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip pytest
pytest -q
```

Run a specific test file:

```bash
pytest tests/test_room.py -q
```
