import json
import os
from student import Student


class AttendanceManager:
    def __init__(self, storage_file: str = "attendance_data.json"):
        self.storage_file = storage_file
        self.students = {}
        self.load_data()

    def add_student(self, student_id: str, name: str, department: str) -> bool:
        student_id = student_id.strip()
        if not student_id:
            raise ValueError("Student ID cannot be empty.")
        if student_id in self.students:
            raise ValueError(f"Student with ID '{student_id}' already exists.")
        if not name.strip():
            raise ValueError("Student name cannot be empty.")
        if not department.strip():
            raise ValueError("Department cannot be empty.")

        self.students[student_id] = Student(student_id, name, department)
        self.save_data()
        return True

    def mark_attendance(self, student_id: str, status: bool) -> bool:
        student_id = student_id.strip()
        if student_id not in self.students:
            raise ValueError(f"Student with ID '{student_id}' not found.")
        
        self.students[student_id].mark_attendance(status)
        self.save_data()
        return True

    def get_student(self, student_id: str) -> Student:
        student_id = student_id.strip()
        if student_id not in self.students:
            raise ValueError(f"Student with ID '{student_id}' not found.")
        return self.students[student_id]

    def get_all_students(self) -> list:
        return list(self.students.values())

    def save_data(self) -> None:
        data = {s_id: student.to_dict() for s_id, student in self.students.items()}
        try:
            with open(self.storage_file, "w") as f:
                json.dump(data, f, indent=4)
        except IOError as e:
            raise IOError(f"Failed to save data to file: {e}")

    def load_data(self) -> None:
        if not os.path.exists(self.storage_file):
            return
        try:
            with open(self.storage_file, "r") as f:
                content = f.read()
                if not content.strip():
                    return
                data = json.loads(content)
                self.students = {
                    s_id: Student.from_dict(s_data) for s_id, s_data in data.items()
                }
        except (json.JSONDecodeError, IOError) as e:
            # If file is corrupted, start fresh or handle gracefully
            self.students = {}
