"""File handling with JSON, context managers and try/except/else."""
import json

from .exceptions import StorageError
from .models import Expense, ExpenseBook

DEFAULT_PATH = "expenses.json"


def save(book, path=DEFAULT_PATH):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump([e.to_dict() for e in book], f, indent=2)
    except OSError as err:
        raise StorageError(f"Could not save to {path}: {err}") from err


def load(path=DEFAULT_PATH):
    book = ExpenseBook()
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return book                        # first run: start empty
    except json.JSONDecodeError as err:
        raise StorageError(f"{path} is corrupted: {err}") from err
    else:
        for item in data:
            book.add(Expense.from_dict(item))
    return book


def export_csv(book, path="expenses.csv"):
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write("id,date,category,amount,description\n")
            for e in book:
                f.write(f'{e.id},{e.date},{e.category},{e.amount},"{e.description}"\n')
    except OSError as err:
        raise StorageError(f"Could not export CSV: {err}") from err
