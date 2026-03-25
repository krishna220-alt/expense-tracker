# 💰 Expense Tracker

A command-line expense tracking application built with Python and SQLite. Track your daily spending, view monthly summaries, and analyze expenses by category — all from your terminal.

---

## Features

- **Add Expenses** — Log spending across 7 categories (Food, Transport, Shopping, Education, Health, Entertainment, Other)
- **View All Expenses** — Clean tabular view of all recorded entries
- **Monthly Summary** — Visual bar chart of this month's spending per category
- **Category Breakdown** — All-time totals grouped by category
- **Delete Entries** — Remove incorrect or duplicate records
- **Persistent Storage** — All data stored locally using SQLite (no internet required)

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Language  | Python 3   |
| Database  | SQLite3 (built-in) |
| Interface | CLI (Terminal) |

---

## Getting Started

### Prerequisites
- Python 3.7 or higher

### Installation & Run

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/expense-tracker.git
cd expense-tracker

# 2. Run the app (no extra installs needed)
python expense_tracker.py
```

---

## Usage

```
╔══════════════════════════════════╗
║      💰 Expense Tracker          ║
╠══════════════════════════════════╣
║  1. Add Expense                  ║
║  2. View All Expenses            ║
║  3. Monthly Summary              ║
║  4. Category Breakdown           ║
║  5. Delete Expense               ║
║  6. Exit                         ║
╚══════════════════════════════════╝
```

**Adding an expense:**
1. Select option `1`
2. Choose a category (e.g., Food)
3. Enter the amount
4. Add an optional note

**Monthly Summary** shows a visual bar chart of spending per category for the current month.

---

## Project Structure

```
expense-tracker/
│
├── expense_tracker.py   # Main application
├── expenses.db          # SQLite database (auto-created on first run)
└── README.md
```

---

## Screenshots

> *Add your terminal screenshots here after running the app*

---

## Future Improvements

- Export data to CSV
- Budget alerts when spending exceeds a set limit
- Web interface using Flask

---

## Author

**Krishna Sharma**  
[LinkedIn](https://linkedin.com/in/krishnasharma) · [GitHub](https://github.com/YOUR_USERNAME)
