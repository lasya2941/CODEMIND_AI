import sys
from storage import StorageManager
from attendance import AttendanceManager


def print_menu() -> None:
    print("\n--- Student Attendance Management System ---")
    print("1. Add New Student")
    print("2. View All Registered Students")
    print("3. Mark Attendance (Present/Absent)")
    print("4. View Individual Attendance Records")
    print("5. Calculate Attendance Percentage")
    print("6. View Students Below 75% Attendance")
    print("7. Exit")


def main() -> None:
    storage = StorageManager()
    manager = AttendanceManager(storage)

    while True:
        print_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            print("\n--- Add New Student ---")
            student_id = input("Enter Student ID: ").strip()
            name = input("Enter Full Name: ").strip()
            email = input("Enter Email Address: ").strip()
            try:
                manager.add_student(student_id, name, email)
                print(f"Success: Student '{name}' added successfully.")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "2":
            print("\n--- Registered Students ---")
            students = manager.get_all_students()
            if not students:
                print("No students registered yet.")
            else:
                print(f"{'ID':<15} | {'Name':<25} | {'Email':<30}")
                print("-" * 74)
                for s in students:
                    print(f"{s.student_id:<15} | {s.name:<25} | {s.email:<30}")

        elif choice == "3":
            print("\n--- Mark Attendance ---")
            student_id = input("Enter Student ID: ").strip()
            date_str = input("Enter Date (YYYY-MM-DD): ").strip()
            status = input("Enter Status (Present / Absent): ").strip()
            try:
                manager.mark_attendance(student_id, date_str, status)
                print("Success: Attendance marked successfully.")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "4":
            print("\n--- View Individual Attendance ---")
            student_id = input("Enter Student ID: ").strip()
            try:
                records = manager.get_student_attendance(student_id)
                if not records:
                    print(f"No attendance records found for student ID '{student_id}'.")
                else:
                    print(f"\nAttendance Records for Student ID: {student_id}")
                    print(f"{'Date':<15} | {'Status':<10}")
                    print("-" * 28)
                    for r in records:
                        print(f"{r.attendance_date:<15} | {r.status:<10}")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "5":
            print("\n--- Calculate Attendance Percentage ---")
            student_id = input("Enter Student ID: ").strip()
            try:
                pct = manager.calculate_attendance_percentage(student_id)
                records = manager.get_student_attendance(student_id)
                print(f"Student ID: {student_id}")
                print(f"Total Classes Recorded: {len(records)}")
                print(f"Attendance Percentage: {pct}%")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "6":
            print("\n--- Students Below 75% Attendance ---")
            low_attendance = manager.get_low_attendance_students(75.0)
            if not low_attendance:
                print("No students found below 75% attendance (or no records available).")
            else:
                print(f"{'ID':<15} | {'Name':<25} | {'Classes':<10} | {'Percentage':<10}")
                print("-" * 66)
                for item in low_attendance:
                    s = item["student"]
                    print(f"{s.student_id:<15} | {s.name:<25} | {item['total_classes']:<10} | {item['percentage']}%      ")

        elif choice == "7":
            print("Exiting program. Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()