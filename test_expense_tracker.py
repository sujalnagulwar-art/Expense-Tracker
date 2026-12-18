import os
import tempfile
import unittest
from datetime import date

from expense_tracker import analytics, storage
from expense_tracker.exceptions import InvalidAmountError, InvalidCategoryError
from expense_tracker.models import Expense, ExpenseBook, RecurringExpense


class TestModels(unittest.TestCase):
    def test_invalid_amount(self):
        with self.assertRaises(InvalidAmountError):
            Expense("abc", "food")
        with self.assertRaises(InvalidAmountError):
            Expense(-5, "food")

    def test_invalid_category(self):
        with self.assertRaises(InvalidCategoryError):
            Expense(10, "spaceships")

    def test_recurring_yearly_cost(self):
        self.assertEqual(RecurringExpense(10, "bills", frequency="monthly").yearly_cost(), 120)

    def test_sorting(self):
        a = Expense(5, "food", when=date(2026, 1, 2))
        b = Expense(5, "food", when=date(2026, 1, 1))
        self.assertEqual(sorted([a, b]), [b, a])


class TestAnalytics(unittest.TestCase):
    def setUp(self):
        self.items = [Expense(10, "food", "lunch", date(2026, 1, 5)),
                      Expense(30, "bills", "power", date(2026, 2, 1)),
                      Expense(5, "food", "snack", date(2026, 2, 3))]

    def test_totals(self):
        self.assertEqual(analytics.totals_by_category(self.items), {"food": 15, "bills": 30})

    def test_generators(self):
        self.assertEqual(list(analytics.monthly_totals(self.items)),
                         [("2026-01", 10), ("2026-02", 35)])
        self.assertEqual(list(analytics.running_total(self.items))[-1][1], 45)

    def test_closure(self):
        check = analytics.make_budget_checker(100)
        check(30)
        self.assertEqual(check(20), 50)


class TestStorage(unittest.TestCase):
    def test_roundtrip(self):
        book = ExpenseBook()
        book.add(Expense(12.5, "food", "pizza"))
        book.add(RecurringExpense(40, "bills", "gym", frequency="monthly"))
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "data.json")
            storage.save(book, path)
            loaded = storage.load(path)
        self.assertEqual(len(loaded), 2)
        self.assertIsInstance(loaded[1], RecurringExpense)


if __name__ == "__main__":
    unittest.main()
