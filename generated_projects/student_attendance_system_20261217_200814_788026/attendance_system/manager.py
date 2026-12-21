from typing import Dict, List, Tuple
from attendance_system.models import Student, AttendanceRecord
from attendance_system.storage import JSONStorage


class AttendanceManager:
    def __init__(self, storage: JSONStorage = None):
        self.storage = storage if storage else JSONStorage()
        self.students: Dict[str, Student] = self.storage.load_students()
        self.attendance_records: List[AttendanceRecord] = (
            self.storage.load_attendance()
        )

    def add_student(self, student_id: str, name: str, department: str) -> Student:
        if student_id in self.students:
            raise ValueError(
                f"Student with ID '{student_id}' already registered."
            )
        student = Student(student_id, name, department)
        self.students[student.student_id] = student
        self.storage.save_students(self.students)
        return student

    def get_all_students(self) -> List[Student]:
        return list(self.students.values())

    def mark_attendance(
        self, student_id: str, date: str, status: str
    ) -> AttendanceRecord:
        if student_id not in self.students:
            raise ValueError(f"Student with ID '{student_id}' not found.")

        # Check for duplicate attendance entry
        for record in self.attendance_records:
            if record.student_id == student_id and record.date == date:
                raise ValueError(
                    f"Attendance for student '{student_id}' on date '{date}' is already marked."
                )

        record = AttendanceRecord(student_id, date, status)
        self.attendance_records.append(record)
        self.storage.save_attendance(self.attendance_records)
        return record

    def get_student_attendance(self, student_id: str) -> List[AttendanceRecord]:
        if student_id not in self.students:
            raise ValueError(f"Student with ID '{student_id}' not found.")
        return [
            r for r in self.attendance_records if r.student_id == student_id
        ]

    _get_student_attendance = get_student_attendance

    def calculate_attendance_percentage(self, student_id: str) -> float:
        if student_id not in self.students:
            raise ValueError(f"Student with ID '{student_id}' not found.")

        records = self.get_student_attendance(student_id)
        total_classes = len(records)
        if total_classes == 0:
            return 0.0

        present_count = sum(1 for r in records if r.status == "Present")
        return round((present_count / total_classes) * 100, 2)

    def get_low_attendance_students(
        self, threshold: float = 75.0
    ) -> List[Tuple[Student, float, int]]:
        low_attendance_list = []
        for student_id, student in self.students.items():
            records = self.get_student_attendance(student_id)
            if len(records) == 0:
                continue
            percentage = self.calculate_attendance_percentage(student_id)
            if percentage < threshold:
                low_attendance_list.append((student, percentage, len(records)))
        return low_attendance_list
