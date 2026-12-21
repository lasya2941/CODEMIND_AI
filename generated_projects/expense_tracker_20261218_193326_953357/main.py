import sys
from expense_tracker.tracker import ExpenseTracker

def print_menu():
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search Expenses by Category")
    print("4. Calculate Total Expenses")
    print("5. Calculate Monthly Expenses")
    print("6. Display Highest Expense")
    print("7. Delete Expense by ID")
    print("8. Exit")

def main():
    tracker = ExpenseTracker()
    
    while True:
        print_menu()
        choice = input("Choose an option (1-8): ").strip()
        
        if choice == '1':
            try:
                amount_str = input("Enter amount: ")
                amount = float(amount_str)
                category = input("Enter category: ")
                date = input("Enter date (YYYY-MM-DD): ")
                description = input("Enter description: ")
                
                exp = tracker.add_expense(amount, category, date, description)
                print(f"Success! Expense added with ID {exp.id}.")
            except ValueError as e:
                print(f"Error: {e}")
                
        elif choice == '2':
            expenses = tracker.get_all_expenses()
            if not expenses:
                print("No expenses recorded yet.")
            else:
                print("\nID | Amount | Category | Date | Description")
                print("-" * 50)
                for exp in expenses:
                    print(f"{exp.id} | ${exp.amount:.2f} | {exp.category} | {exp.date} | {exp.description}")
                    
        elif choice == '3':
            category = input("Enter category to search: ")
            expenses = tracker.search_by_category(category)
            if not expenses:
                print(f"No expenses found for category '{category}'.")
            else:
                print(f"\nExpenses in category '{category}':")
                for exp in expenses:
                    print(f"ID: {exp.id} | Amount: ${exp.amount:.2f} | Date: {exp.date} | Desc: {exp.description}")
                    
        elif choice == '4':
            total = tracker.calculate_total()
            print(f"\nTotal Expenses: ${total:.2f}")
            
        elif choice == '5':
            year_month = input("Enter year and month (YYYY-MM): ")
            try:
                monthly_total = tracker.calculate_monthly(year_month)
                print(f"\nTotal for {year_month}: ${monthly_total:.2f}")
            except ValueError as e:
                print(f"Error: {e}")
                
        elif choice == '6':
            highest = tracker.get_highest_expense()
            if not highest:
                print("No expenses recorded yet.")
            else:
                print(f"\nHighest Expense:\nID: {highest.id}\nAmount: ${highest.amount:.2f}\nCategory: {highest.category}\nDate: {highest.date}\nDescription: {highest.description}")
                
        elif choice == '7':
            try:
                exp_id = int(input("Enter expense ID to delete: "))
                if tracker.delete_expense(exp_id):
                    print(f"Expense ID {exp_id} successfully deleted.")
                else:
                    print(f"Expense ID {exp_id} not found.")
            except ValueError:
                print("Error: Invalid ID format. Please enter a valid number.")
                
        elif choice == '8':
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Please choose a number between 1 and 8.")

if __name__ == "__main__":
    main()
