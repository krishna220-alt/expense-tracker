import sqlite3
import datetime
import os

DB_NAME = "expenses.db"

# ── Database Setup ──────────────────────────────────────────────────────────

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            date      TEXT    NOT NULL,
            category  TEXT    NOT NULL,
            amount    REAL    NOT NULL,
            note      TEXT
        )
    ''')
    conn.commit()
    conn.close()

# ── Core Functions ───────────────────────────────────────────────────────────

def add_expense(category, amount, note=""):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    date = datetime.date.today().isoformat()
    c.execute(
        "INSERT INTO expenses (date, category, amount, note) VALUES (?, ?, ?, ?)",
        (date, category.capitalize(), amount, note)
    )
    conn.commit()
    conn.close()
    print(f"\n  ✓ Added ₹{amount:.2f} under '{category.capitalize()}'\n")


def view_all():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT id, date, category, amount, note FROM expenses ORDER BY date DESC")
    rows = c.fetchall()
    conn.close()

    if not rows:
        print("\n  No expenses recorded yet.\n")
        return

    print("\n" + "─" * 58)
    print(f"  {'ID':<4} {'Date':<12} {'Category':<14} {'Amount':>9}  Note")
    print("─" * 58)
    for row in rows:
        note = row[4] if row[4] else "-"
        print(f"  {row[0]:<4} {row[1]:<12} {row[2]:<14} ₹{row[3]:>8.2f}  {note}")
    print("─" * 58 + "\n")


def monthly_summary():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    month = datetime.date.today().strftime("%Y-%m")
    c.execute(
        "SELECT category, SUM(amount) FROM expenses WHERE date LIKE ? GROUP BY category ORDER BY SUM(amount) DESC",
        (f"{month}%",)
    )
    rows = c.fetchall()
    c.execute("SELECT SUM(amount) FROM expenses WHERE date LIKE ?", (f"{month}%",))
    total = c.fetchone()[0] or 0
    conn.close()

    print(f"\n  📅 Monthly Summary — {month}")
    print("─" * 38)
    if not rows:
        print("  No expenses this month.\n")
        return
    for category, amt in rows:
        bar = "█" * int(amt / max(total, 1) * 20)
        print(f"  {category:<14} ₹{amt:>8.2f}  {bar}")
    print("─" * 38)
    print(f"  {'TOTAL':<14} ₹{total:>8.2f}\n")


def category_summary():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT category, SUM(amount), COUNT(*) FROM expenses GROUP BY category ORDER BY SUM(amount) DESC")
    rows = c.fetchall()
    conn.close()

    if not rows:
        print("\n  No data yet.\n")
        return

    print("\n  📊 All-Time Category Breakdown")
    print("─" * 44)
    print(f"  {'Category':<16} {'Total':>10}  {'Entries':>7}")
    print("─" * 44)
    for cat, amt, count in rows:
        print(f"  {cat:<16} ₹{amt:>9.2f}  {count:>7}")
    print("─" * 44 + "\n")


def delete_expense():
    view_all()
    try:
        eid = int(input("  Enter ID to delete: "))
        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        c.execute("DELETE FROM expenses WHERE id = ?", (eid,))
        if c.rowcount:
            print(f"\n  ✓ Expense #{eid} deleted.\n")
        else:
            print(f"\n  ✗ ID {eid} not found.\n")
        conn.commit()
        conn.close()
    except ValueError:
        print("\n  Invalid input.\n")


# ── Menu ─────────────────────────────────────────────────────────────────────

CATEGORIES = ["Food", "Transport", "Shopping", "Education", "Health", "Entertainment", "Other"]

def add_menu():
    print("\n  Categories:")
    for i, cat in enumerate(CATEGORIES, 1):
        print(f"    {i}. {cat}")
    try:
        choice = int(input("  Choose category (1-7): "))
        if not 1 <= choice <= 7:
            print("  Invalid choice.\n"); return
        category = CATEGORIES[choice - 1]
        amount = float(input("  Amount (₹): "))
        if amount <= 0:
            print("  Amount must be positive.\n"); return
        note = input("  Note (optional, press Enter to skip): ").strip()
        add_expense(category, amount, note)
    except ValueError:
        print("\n  Invalid input.\n")


def main():
    init_db()
    menu = """
╔══════════════════════════════════╗
║      💰 Expense Tracker          ║
╠══════════════════════════════════╣
║  1. Add Expense                  ║
║  2. View All Expenses            ║
║  3. Monthly Summary              ║
║  4. Category Breakdown           ║
║  5. Delete Expense               ║
║  6. Exit                         ║
╚══════════════════════════════════╝"""

    while True:
        print(menu)
        choice = input("  Choose option: ").strip()
        if   choice == "1": add_menu()
        elif choice == "2": view_all()
        elif choice == "3": monthly_summary()
        elif choice == "4": category_summary()
        elif choice == "5": delete_expense()
        elif choice == "6": print("\n  Bye! 👋\n"); break
        else: print("\n  Invalid option.\n")


if __name__ == "__main__":
    main()
