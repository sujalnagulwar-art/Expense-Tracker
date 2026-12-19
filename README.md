# 💰 Expense Tracker CLI

A command-line expense tracker built as my capstone for **Cisco Networking Academy – Python Essentials 2 (PCAP prep)**.

## Features
- Add one-off and recurring expenses with validation
- List, search and delete expenses
- Report: spending by category (text bar chart), top 3, monthly totals, yearly cost of recurring items, budget remaining
- Data saved to JSON, export to CSV
- Unit tests with `unittest`

## Run it
```bash
python main.py          # normal
python main.py --demo   # start with random sample data
python -m unittest discover -s tests -v
```

## PE2 concepts used (where to find them)
| Concept | File |
|---|---|
| Modules & packages, `__init__.py`, relative imports | `expense_tracker/` |
| Custom exceptions & exception hierarchy, `raise ... from` | `exceptions.py` |
| Classes, inheritance, `super()`, overriding | `models.py` |
| Properties (getter/setter), `@staticmethod`, `@classmethod` | `models.py` |
| Magic methods: `__str__`, `__repr__`, `__eq__`, `__lt__`, `__len__`, `__iter__`, `__getitem__`, `__contains__` | `models.py` |
| Generators (`yield`) | `analytics.py` |
| Closures & `nonlocal` | `analytics.py` |
| Lambda, `map`/`filter`/`reduce`, `sorted(key=)` | `analytics.py` |
| Decorators with `functools.wraps` | `decorators.py` |
| File I/O, context managers, JSON, `try/except/else` | `storage.py` |
| Strings & f-string formatting, `datetime`, `random`, `platform` | `cli.py` |
| Testing with `unittest`, `assertRaises` | `tests/` |

## Project structure
```
expense-tracker/
├── main.py
├── expense_tracker/
│   ├── __init__.py
│   ├── analytics.py
│   ├── cli.py
│   ├── decorators.py
│   ├── exceptions.py
│   ├── models.py
│   └── storage.py
└── tests/test_expense_tracker.py
```
Author - Sujal Nagulwar
