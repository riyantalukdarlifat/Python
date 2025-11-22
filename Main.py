import json
import os

DATA_FILE = "expenses.json"

def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)

def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    expenses = load_expenses()
    expenses.append({"name": name, "amount": amount})
    save_expenses(expenses)
    print("Expense added successfully!\n")

def view_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses yet.\n")
        return
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp['name']} - ${exp['amount']}")
    print()

def total_expenses():
    expenses = load_expenses()
    total = sum(exp["amount"] for exp in expenses)
    print(f"Total spent: ${total}\n")

def menu():
    while True:
        print("=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Spending")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    menu()
