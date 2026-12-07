import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import expense_tracker as et


class TestExpenseTracker(unittest.TestCase):
    def setUp(self):
        self.expenses = []

    def test_add_expense(self):
        e = et.add_expense(self.expenses, 100, "Food", "Lunch")
        self.assertEqual(e["id"], 1)
        self.assertEqual(len(self.expenses), 1)

    def test_invalid_amount(self):
        with self.assertRaises(ValueError):
            et.add_expense(self.expenses, -5, "Food")

    def test_delete(self):
        et.add_expense(self.expenses, 50, "Travel")
        self.assertTrue(et.delete_expense(self.expenses, 1))
        self.assertFalse(et.delete_expense(self.expenses, 99))

    def test_totals(self):
        et.add_expense(self.expenses, 100, "Food")
        et.add_expense(self.expenses, 50, "Food")
        et.add_expense(self.expenses, 25, "Bills")
        self.assertEqual(et.total_spent(self.expenses), 175)
        self.assertEqual(et.category_summary(self.expenses)["Food"], 150)


if __name__ == "__main__":
    unittest.main()
