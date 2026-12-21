import sys
from attendance_manager import AttendanceManager


def print_menu() -> None:
    print("\n--- Student Attendance Management System ---")
    print("1. Add Student")
    print("2. Mark Attendance")
    print("3. View All Students")
    print("4. Search Student by ID")
    print("5. Display Attendance Percentage")
    print("6. Exit")


def main() -> None:
    manager = AttendanceManager()

    while True:
        print_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            try:
                s_id = input("Enter Student ID: ")
                name = input("Enter Student Name: ")
                dept = input("Enter Department: ")
                manager.add_student(s_id, name, dept)
                print("Student added successfully!")
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

        elif choice == '2':
            try:
                s_id = input("Enter Student ID: ")
                status_input = input("Mark Attendance - (P)resent / (A)bsent: ").strip().upper()
                if status_input == 'P':
                    status = True
                elif status_input == 'A':
                    status = False
                else:
                    print("Invalid status input. Please enter 'P' or 'A'.")
                    continue
                
                manager.mark_attendance(s_id, status)
                print("Attendance marked successfully!")
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

        elif choice == '3':
            students = manager.get_all_students()
            if not students:
                print("No students found in the system.")
            else:
                print("\n--- All Students ---")
                for s in students:
                    print(f"ID: {s.student_id} | Name: {s.name} | Department: {s.department}")

        elif choice == '4':
            try:
                s_id = input("Enter Student ID to search: ")
                s = manager.get_student(s_id)
                print(f"\nFound Student:")
                print(f"ID: {s.student_id}")
                print(f"Name: {s.name}")
                print(f"Department: {s.department}")
                print(f"Total Classes: {len(s.attendance_records)}")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == '5':
            students = manager.get_all_students()
            if not students:
                print("No students found in the system.")
            else:
                print("\n--- Attendance Percentages ---")
                for s in students:
                    pct = s.get_attendance_percentage()
                    print(f"ID: {s.student_id} | Name: {s.name} | Attendance: {pct}%")

        elif choice == '6':
            print("Exiting program. Goodbye!")
            sys.exit(0)

        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()