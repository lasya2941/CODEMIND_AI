import sys
from expense_tracker.storage import Storage
from expense_tracker.tracker import ExpenseTracker

def print_menu():
    print("\n--- Expense Tracker System ---")
    print("1. Add New Expense")
    print("2. View All Expenses")
    print("3. Search Expenses by Category")
    print("4. Calculate Total Expenses")
    print("5. Calculate Monthly Expenses")
    print("6. Display Highest Expense")
    print("7. Delete Expense by ID")
    print("8. Exit")

def main():
    storage = Storage("expenses.json")
    tracker = ExpenseTracker(storage)

    while True:
        print_menu()
        choice = input("Enter your choice (1-8): ").strip()

        if choice == '1':
            try:
                amount_str = input("Enter amount: ")
                amount = float(amount_str)
                category = input("Enter category: ")
                date = input("Enter date (YYYY-MM-DD): ")
                description = input("Enter description: ")

                exp = tracker.add_expense(amount, category, date, description)
                print(f"Success! Added expense with ID {exp.id}.")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == '2':
            expenses = tracker.get_all_expenses()
            if not expenses:
                print("No expenses recorded yet.")
            else:
                print("\n--- All Expenses ---")
                for e in expenses:
                    print(f"ID: {e.id} | Amount: ${e.amount:.2f} | Category: {e.category} | Date: {e.date} | Desc: {e.description}")
        elif choice == '3':
            category = input("Enter category to search: ")
            results = tracker.search_by_category(category)
            if not results:
                print(f"No expenses found for category '{category}'.")
            else:
                print(f"\n--- Expenses in Category '{category}' ---")
                for e in results:
                    print(f"ID: {e.id} | Amount: ${e.amount:.2f} | Date: {e.date} | Desc: {e.description}")
        elif choice == '4':
            total = tracker.calculate_total()
            print(f"Total Expenses: ${total:.2f}")
        elif choice == '5':
            year_month = input("Enter year and month (YYYY-MM): ")
            monthly_total = tracker.calculate_monthly(year_month)
            print(f"Total Expenses for {year_month}: ${monthly_total:.2f}")
        elif choice == '6':
            highest = tracker.get_highest_expense()
            if not highest:
                print("No expenses recorded yet.")
            else:
                print(f"\nHighest Expense:\nID: {highest.id} | Amount: ${highest.amount:.2f} | Category: {highest.category} | Date: {highest.date} | Desc: {highest.description}")
        elif choice == '7':
            try:
                id_str = input("Enter expense ID to delete: ")
                exp_id = int(id_str)
                success = tracker.delete_expense(exp_id)
                if success:
                    print(f"Successfully deleted expense ID {exp_id}.")
                else:
                    print(f"Expense with ID {exp_id} not found.")
            except ValueError:
                print("Error: ID must be a valid integer.")
        elif choice == '8':
            print("Exiting Expense Tracker. Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Please enter a number between 1 and 8.")

if __name__ == "__main__":
    main()
