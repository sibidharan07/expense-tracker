"""Expense Tracker - a simple command-line app to record and analyse expenses.

Data is stored in a local JSON file (expenses.json).
"""

import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"
CATEGORIES = ["Food", "Travel", "Shopping", "Bills", "Education", "Entertainment", "Other"]


def load_expenses(path=DATA_FILE):
    """Load expenses from the JSON file. Returns an empty list if none exist."""
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print("Warning: could not read data file. Starting fresh.")
        return []


def save_expenses(expenses, path=DATA_FILE):
    """Save the expenses list to the JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=4)


def add_expense(expenses, amount, category, description="", date=None):
    """Add a new expense and return it."""
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    next_id = max((e["id"] for e in expenses), default=0) + 1
    expense = {
        "id": next_id,
        "amount": round(float(amount), 2),
        "category": category,
        "description": description,
        "date": date or datetime.now().strftime("%Y-%m-%d"),
    }
    expenses.append(expense)
    return expense


def delete_expense(expenses, expense_id):
    """Delete an expense by id. Returns True if deleted."""
    for e in expenses:
        if e["id"] == expense_id:
            expenses.remove(e)
            return True
    return False


def total_spent(expenses):
    return round(sum(e["amount"] for e in expenses), 2)


def category_summary(expenses):
    """Return a dict of category -> total amount."""
    summary = {}
    for e in expenses:
        summary[e["category"]] = round(summary.get(e["category"], 0) + e["amount"], 2)
    return summary


def monthly_summary(expenses, year_month):
    """Return expenses for a given 'YYYY-MM'."""
    return [e for e in expenses if e["date"].startswith(year_month)]


def export_csv(expenses, path="expenses.csv"):
    import csv
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "date", "category", "amount", "description"])
        writer.writeheader()
        writer.writerows(expenses)


def print_table(expenses):
    if not expenses:
        print("\nNo expenses found.")
        return
    print(f"\n{'ID':<5}{'Date':<12}{'Category':<15}{'Amount':>10}  Description")
    print("-" * 60)
    for e in expenses:
        print(f"{e['id']:<5}{e['date']:<12}{e['category']:<15}{e['amount']:>10.2f}  {e['description']}")
    print("-" * 60)
    print(f"{'Total':<32}{total_spent(expenses):>10.2f}")


def choose_category():
    print("\nCategories:")
    for i, c in enumerate(CATEGORIES, 1):
        print(f"  {i}. {c}")
    while True:
        choice = input("Choose category number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print("Invalid choice, try again.")


def menu():
    expenses = load_expenses()
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Delete expense")
        print("4. Category summary")
        print("5. Monthly report")
        print("6. Export to CSV")
        print("7. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            try:
                amount = float(input("Amount: "))
                category = choose_category()
                desc = input("Description (optional): ").strip()
                add_expense(expenses, amount, category, desc)
                save_expenses(expenses)
                print("Expense added!")
            except ValueError as err:
                print(f"Error: {err}")
        elif choice == "2":
            print_table(expenses)
        elif choice == "3":
            print_table(expenses)
            try:
                eid = int(input("Enter ID to delete: "))
                if delete_expense(expenses, eid):
                    save_expenses(expenses)
                    print("Deleted.")
                else:
                    print("ID not found.")
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "4":
            summary = category_summary(expenses)
            if not summary:
                print("\nNo data yet.")
            else:
                print("\nSpending by category:")
                for cat, amt in sorted(summary.items(), key=lambda x: -x[1]):
                    print(f"  {cat:<15}{amt:>10.2f}")
                print(f"  {'TOTAL':<15}{total_spent(expenses):>10.2f}")
        elif choice == "5":
            ym = input("Enter month (YYYY-MM): ").strip()
            print_table(monthly_summary(expenses, ym))
        elif choice == "6":
            export_csv(expenses)
            print("Exported to expenses.csv")
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()
