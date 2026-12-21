import sys
from database import Database
from manager import EmployeeManager

def print_menu():
    print("\n--- Employee Management System ---")
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Search Employee")
    print("4. Update Employee Salary")
    print("5. Delete Employee")
    print("6. Exit")

def get_valid_salary() -> float:
    while True:
        try:
            salary = float(input("Enter Salary ($): ").strip())
            if salary < 0:
                print("Salary cannot be negative. Try again.")
                continue
            return salary
        except ValueError:
            print("Invalid input. Please enter a valid number for salary.")

def main():
    db = Database("employees.json")
    manager = EmployeeManager(db)

    while True:
        print_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            print("\n--- Add Employee ---")
            emp_id = input("Enter Employee ID: ").strip()
            name = input("Enter Name: ").strip()
            department = input("Enter Department: ").strip()
            salary = get_valid_salary()

            try:
                manager.add_employee(emp_id, name, department, salary)
                print(f"Success: Employee '{name}' added successfully.")
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

        elif choice == "2":
            print("\n--- All Employees ---")
            employees = manager.view_employees()
            if not employees:
                print("No employees found in the system.")
            else:
                for emp in employees:
                    print(emp)

        elif choice == "3":
            print("\n--- Search Employee ---")
            keyword = input("Enter ID, Name, or Department to search: ").strip()
            try:
                results = manager.search_employee(keyword)
                if not results:
                    print("No matching employees found.")
                else:
                    print(f"Found {len(results)} matching employee(s):")
                    for emp in results:
                        print(emp)
            except Exception as e:
                print(f"An error occurred during search: {e}")

        elif choice == "4":
            print("\n--- Update Employee Salary ---")
            emp_id = input("Enter Employee ID to update: ").strip()
            new_salary = get_valid_salary()
            try:
                manager.update_salary(emp_id, new_salary)
                print(f"Success: Salary updated for Employee ID '{emp_id}'.")
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

        elif choice == "5":
            print("\n--- Delete Employee ---")
            emp_id = input("Enter Employee ID to delete: ").strip()
            confirm = input(f"Are you sure you want to delete employee '{emp_id}'? (y/n): ").strip().lower()
            if confirm == 'y':
                try:
                    manager.delete_employee(emp_id)
                    print(f"Success: Employee ID '{emp_id}' deleted successfully.")
                except ValueError as e:
                    print(f"Error: {e}")
                except Exception as e:
                    print(f"An unexpected error occurred: {e}")
            else:
                print("Deletion cancelled.")

        elif choice == "6":
            print("Exiting Employee Management System. Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__mainmain__" or __name__ == "__main__":
    main()
