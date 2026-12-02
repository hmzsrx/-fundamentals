# Python Fundamentals

A daily practice repository for building strong Python fundamentals. Each day covers a focused set of exercises, with automated tests to verify the solutions.

**Progress:** Day 1 → Day 5 (ongoing)

---

## Repository Structure

```
fundamentals/
├── day1/            # Exercises — problem1.py … problem10.py
├── day2/
├── day3/
├── day4/
├── day5/
├── test day1/       # pytest tests for Day 1
├── test day2/       # pytest tests for Day 2
├── test day3/       # pytest tests for Day 3
├── test day4/       # pytest tests for Day 4
└── pytest.ini       # pytest configuration
```

Each `dayN/problemM.py` contains one function that solves that day's exercise M. Tests live in the matching `test dayN/` folder.

---

## Topics Covered

| Day | Focus Area |
|-----|------------|
| 1 | Conditionals, functions, return values, loops, strings, exceptions |
| 2 | Lists, dictionaries, counting, bug fixing, input validation |
| 3 | `while` loops, nested loops, matrices (transpose, add, multiply) |
| 4 | String processing, text cleaning, type conversion, formatting, modules |
| 5 | Object-oriented programming: classes, methods, `__str__`, inheritance |

---

## Requirements

- Python 3.11+
- pytest

```bash
pip install pytest
```

---

## Running the Tests

Run the full suite from the repository root:

```bash
py -3.11 -m pytest
```

Run a single day's tests:

```bash
py -3.11 -m pytest "test day1"
```

Run a specific test file:

```bash
py -3.11 -m pytest "test day1/test_p1.py"
```

`pytest.ini` sets `pythonpath = .`, so exercises can be imported directly (e.g. `from day4.problem2 import clean_text`).

> Note: Tests currently cover Days 1–4.

---

## Conventions

- One exercise per file, one primary function per file.
- Each day's work is committed separately for a clear learning history.
- Tests are written alongside exercises and kept in the matching `test dayN/` folder.
