class Student:
    def __init__(self, student_id: str, name: str, department: str):
        self.student_id = student_id.strip()
        self.name = name.strip()
        self.department = department.strip()
        self.attendance_records = []  # List of booleans or strings: True/False or 'Present'/'Absent'

    def mark_attendance(self, status: bool):
        self.attendance_records.append(status)

    def get_attendance_percentage(self) -> float:
        if not self.attendance_records:
            return 0.0
        present_count = sum(1 for record in self.attendance_records if record is True)
        total_classes = len(self.attendance_records)
        return round((present_count / total_classes) * 100, 2)

    def to_dict(self) -> dict:
        return {
            "student_id": self.student_id,
            "name": self.name,
            "department": self.department,
            "attendance_records": self.attendance_records
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Student':
        student = cls(
            student_id=data["student_id"],
            name=data["name"],
            department=data["department"]
        )
        student.attendance_records = data.get("attendance_records", [])
        return student
