# 💰 Expense Tracker

A simple command-line **Expense Tracker** built with Python. Record daily expenses, view summaries by category or month, and export your data to CSV.

## Features
- Add expenses with amount, category, description and date
- View all expenses in a clean table
- Delete expenses by ID
- Category-wise spending summary
- Monthly report
- Export to CSV
- Data saved automatically in a local JSON file

## Requirements
- Python 3.7+ (no external libraries needed)

## How to Run
```bash
git clone https://github.com/<your-username>/expense-tracker.git
cd expense-tracker
python expense_tracker.py
```

## Run Tests
```bash
python -m unittest discover tests
```

## Project Structure
```
expense-tracker/
├── expense_tracker.py
├── tests/
│   └── test_expense_tracker.py
├── README.md
├── LICENSE
└── .gitignore
```

## Future Improvements
- Budget limits and alerts
- Charts using matplotlib
- GUI version with Tkinter

## Author
R. Sibidharan
