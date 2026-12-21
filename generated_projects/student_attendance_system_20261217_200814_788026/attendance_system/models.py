from datetime import datetime


class Student:
    def __init__(self, student_id: str, name: str, department: str):
        self.student_id = student_id.strip()
        self.name = name.strip()
        self.department = department.strip()

        if not self.student_id:
            raise ValueError("Student ID cannot be empty.")
        if not self.name:
            raise ValueError("Student name cannot be empty.")
        if not self.department:
            raise ValueError("Department cannot be empty.")

    def to_dict(self) -> dict:
        return {
            "student_id": self.student_id,
            "name": self.name,
            "department": self.department,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            student_id=data["student_id"],
            name=data["name"],
            department=data["department"],
        )


class AttendanceRecord:
    def __init__(self, student_id: str, date: str, status: str):
        self.student_id = student_id.strip()
        self.date = date.strip()
        self.status = status.strip().capitalize()

        if not self.student_id:
            raise ValueError("Student ID cannot be empty.")

        try:
            datetime.strptime(self.date, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format.")

        if self.status not in ["Present", "Absent"]:
            raise ValueError("Status must be either 'Present' or 'Absent'.")

    """Model for student attendance record."""

    def to_dict(self) -> dict:
        return {
            "student_id": self.student_id,
            "date": self.date,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            student_id=data["student_id"],
            date=data["date"],
            status=data["status"],
        )
