import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"


def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        return []


def save_expenses(expenses):
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    category = input("Enter category (e.g., Food, Travel, Bills): ").strip().title()
    if not category:
        category = "General"

    note = input("Enter a short note (optional): ").strip()
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    expenses.append({
        "amount": amount,
        "category": category,
        "note": note,
        "date": date_str
    })
    save_expenses(expenses)
    print("Expense added successfully!\n")


def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded yet.\n")
        return

    print("\n--- All Expenses ---")
    for idx, item in enumerate(expenses, start=1):
        note_text = f" ({item['note']})" if item["note"] else ""
        print(f"{idx}. [{item['date']}] {item['category']}: {item['amount']:.2f}{note_text}")
    print()


def view_summary(expenses):
    if not expenses:
        print("\nNo expenses to summarize.\n")
        return

    totals = {}
    grand_total = 0.0
    for item in expenses:
        cat = item["category"]
        totals[cat] = totals.get(cat, 0.0) + item["amount"]
        grand_total += item["amount"]

    print("\n--- Spending by Category ---")
    for cat, total in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        print(f"{cat}: {total:.2f}")
    print(f"Total Spent: {grand_total:.2f}\n")


def main():
    expenses = load_expenses()
    while True:
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Summary by Category")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_summary(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
