from datetime import date
from typing import Dict, Any


class Student:
    def __init__(self, student_id: str, name: str, email: str):
        if not student_id or not student_id.strip():
            raise ValueError("Student ID cannot be empty.")
        if not name or not name.strip():
            raise ValueError("Student name cannot be empty.")
        if not email or not email.strip() or "@" not in email:
            raise ValueError("Invalid email address.")
            
        self.student_id = student_id.strip()
        self.name = name.strip()
        self.email = email.strip()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "student_id": self.student_id,
            "name": self.name,
            "email": self.email,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Student":
        return cls(
            student_id=data["student_id"],
            name=data["name"],
            email=data["email"]
        )


class AttendanceRecord:
    def __init__(self, student_id: str, attendance_date: str, status: str):
        if not student_id or not student_id.strip():
            raise ValueError("Student ID cannot be empty.")
        
        # Validate date format YYYY-MM-DD
        try:
            parsed_date = date.fromisoformat(attendance_date)
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format.")

        status_upper = status.strip().upper()
        if status_upper not in ("PRESENT", "ABSENT"):
            raise ValueError("Status must be either 'Present' or 'Absent'.")

        self.student_id = student_id.strip()
        self.attendance_date = parsed_date.isoformat()
        self.status = status_upper

    def to_dict(self) -> Dict[str, Any]:
        return {
            "student_id": self.student_id,
            "attendance_date": self.attendance_date,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "AttendanceRecord":
        return cls(
            student_id=data["student_id"],
            attendance_date=data["attendance_date"],
            status=data["status"]
        )
