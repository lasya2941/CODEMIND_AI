import json
import os
from typing import Dict, List
from attendance_system.models import Student, AttendanceRecord


class JSONStorage:
    def __init__(
        self, student_file: str = "students.json", attendance_file: str = "attendance.json"
    ):
        self.student_file = student_file
        self.attendance_file = attendance_file

    def load_students(self) -> Dict[str, Student]:
        if not os.path.exists(self.student_file):
            return {}
        try:
            with open(self.student_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                return {s["student_id"]: Student.from_dict(s) for s in data}
        except (json.JSONDecodeError, KeyError):
            return {}

    def save_students(self, students: Dict[str, Student]) -> None:
        data = [s.to_dict() for s in students.values()]
        with open(self.student_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    def load_attendance(self) -> List[AttendanceRecord]:
        if not os.path.exists(self.attendance_file):
            return []
        try:
            with open(self.attendance_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                return [AttendanceRecord.from_dict(r) for r in data]
        except (json.JSONDecodeError, KeyError):
            return []

    def save_attendance(self, records: List[AttendanceRecord]) -> None:
        data = [r.to_dict() for r in records]
        with open(self.attendance_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
