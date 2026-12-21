import sys
from attendance_system.manager import AttendanceManager


def print_menu() -> None:
    print("\n--- Student Attendance Management System ---")
    print("1. Add New Student")
    print("2. View All Registered Students")
    print("3. Mark Student Attendance")
    print("4. View Attendance Records for a Student")
    print("5. Calculate Attendance Percentage for a Student")
    print("6. View Students with Attendance Below 75%")
    print("7. Exit")


def main() -> None:
    manager = AttendanceManager()

    while True:
        print_menu()
        choice = input("Enter your choice (1-7): ").strip()

        try:
            if choice == "1":
                student_id = input("Enter Student ID: ").strip()
                name = input("Enter Student Name: ").strip()
                department = input("Enter Department: ").strip()
                if not student_id or not name or not department:
                    raise ValueError("Student ID, Name, and Department cannot be empty.")
                manager.add_student(student_id, name, department)
                print(f"Success: Student {name} added successfully.")

            elif choice == "2":
                students = manager.get_all_students()
                if not students:
                    print("No students registered yet.")
                else:
                    print(
                        f"\n{'ID':<15} | {'Name':<20} | {'Department':<15}"
                    )
                    print("-" * 56)
                    for s in students:
                        print(
                            f"{s.student_id:<15} | {s.name:<20} | {s.department:<15}"
                        )

            elif choice == "3":
                student_id = input("Enter Student ID: ").strip()
                date = input("Enter Date (YYYY-MM-DD): ").strip()
                status = input("Enter Status (Present/Absent): ").strip()
                if not student_id or not date or not status:
                    raise ValueError("Student ID, Date, and Status cannot be empty.")
                manager.mark_attendance(student_id, date, status)
                print("Success: Attendance marked successfully.")

            elif choice == "4":
                student_id = input("Enter Student ID: ").strip()
                if not student_id:
                    raise ValueError("Student ID cannot be empty.")
                records = manager.get_student_attendance(student_id)
                if not records:
                    print(f"No attendance records found for student {student_id}.")
                else:
                    print(f"\nAttendance Records for Student: {student_id}")
                    print(f"{'Date':<15} | {'Status':<10}")
                    print("-" * 28)
                    for r in records:
                        print(f"{r.date:<15} | {r.status:<10}")

            elif choice == "5":
                student_id = input("Enter Student ID: ").strip()
                if not student_id:
                    raise ValueError("Student ID cannot be empty.")
                percentage = manager.calculate_attendance_percentage(student_id)
                print(
                    f"Attendance Percentage for {student_id}: {percentage}%"
                )

            elif choice == "6":
                low_attendance = manager.get_low_attendance_students(75.0)
                if not low_attendance:
                    print(
                        "No students found with attendance below 75% (or no attendance recorded)."
                    )
                else:
                    print(
                        "\nStudents with Attendance Below 75% (Recorded Classes > 0):"
                    )
                    print(
                        f"{'ID':<15} | {'Name':<20} | {'Percentage':<10} | {'Total Classes':<15}"
                    )
                    print("-" * 69)
                    for student, pct, total in low_attendance:
                        print(
                            f"{student.student_id:<15} | {student.name:<20} | {pct:<10.2f}% | {total:<15}"
                        )

            elif choice == "7":
                print("Exiting application. Goodbye!")
                sys.exit(0)
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")

        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()