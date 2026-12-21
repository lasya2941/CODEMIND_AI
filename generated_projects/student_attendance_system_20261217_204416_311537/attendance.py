from typing import List, Dict, Any
from models import Student, AttendanceRecord
from storage import StorageManager


class AttendanceManager:
    def __init__(self, storage_manager: StorageManager):
        self.storage = storage_manager
        self.students, self.attendance_records = self.storage.load_data()

    def reload(self) -> None:
        self.students, self.attendance_records = self.storage.load_data()

    def add_student(self, student_id: str, name: str, email: str) -> Student:
        self.reload()
        if any(s.student_id == student_id.strip() for s in self.students):
            raise ValueError(f"Student with ID '{student_id}' already exists.")
        
        student = Student(student_id, name, email)
        self.students.append(student)
        self.storage.save_data(self.students, self.attendance_records)
        return student

    def get_all_students(self) -> List[Student]:
        self.reload()
        return self.students

    def mark_attendance(self, student_id: str, attendance_date: str, status: str) -> AttendanceRecord:
        self.reload()
        
        # Verify student exists
        student_exists = any(s.student_id == student_id.strip() for s in self.students)
        if not student_exists:
            raise ValueError(f"Student with ID '{student_id}' does not exist.")

        # Create object to validate date and status formats
        record = AttendanceRecord(student_id, attendance_date, status)

        # Check for duplicate entry
        for existing in self.attendance_records:
            if existing.student_id == record.student_id and existing.attendance_date == record.attendance_date:
                raise ValueError(f"Attendance for student '{student_id}' on date '{record.attendance_date}' is already marked.")

        self.attendance_records.append(record)
        self.storage.save_data(self.students, self.attendance_records)
        return record

    def get_student_attendance(self, student_id: str) -> List[AttendanceRecord]:
        self.reload()
        student_exists = any(s.student_id == student_id.strip() for s in self.students)
        if not student_exists:
            raise ValueError(f"Student with ID '{student_id}' does not exist.")
            
        return [r for r in self.attendance_records if r.student_id == student_id.strip()]

    def calculate_attendance_percentage(self, student_id: str) -> float:
        records = self.get_student_attendance(student_id)
        total_classes = len(records)
        if total_classes == 0:
            return 0.0
            
        present_count = sum(1 for r in records if r.status == "PRESENT")
        return round((present_count / total_classes) * 100.0, 2)

    def get_low_attendance_students(self, threshold: float = 75.0) -> List[Dict[str, Any]]:
        self.reload()
        low_attendance_list = []
        
        for student in self.students:
            records = [r for r in self.attendance_records if r.student_id == student.student_id]
            # Only consider students who have at least one attendance record
            if len(records) > 0:
                pct = self.calculate_attendance_percentage(student.student_id)
                if pct < threshold:
                    low_attendance_list.append({
                        "student": student,
                        "percentage": pct,
                        "total_classes": len(records)
                    })
        return low_attendance_list
