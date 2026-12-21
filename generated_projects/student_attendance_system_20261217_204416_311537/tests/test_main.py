import os
import pytest
from models import Student, AttendanceRecord
from storage import StorageManager
from attendance import AttendanceManager


@pytest.fixture
def temp_storage(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    file_path = d / "test_attendance.json"
    return StorageManager(str(file_path))


@pytest.fixture
def attendance_manager(temp_storage):
    return AttendanceManager(temp_storage)


def test_student_model_validation():
    student = Student("S001", "Alice Smith", "alice@example.com")
    assert student.student_id == "S001"
    assert student.name == "Alice Smith"
    assert student.email == "alice@example.com"

    with pytest.raises(ValueError):
        Student("", "Alice", "alice@example.com")
    with pytest.raises(ValueError):
        Student("S002", "", "alice@example.com")
    with pytest.raises(ValueError):
        Student("S003", "Alice", "invalid-email")


def test_attendance_record_validation():
    record = AttendanceRecord("S001", "2023-10-01", "Present")
    assert record.student_id == "S001"
    assert record.attendance_date == "2023-10-01"
    assert record.status == "PRESENT"

    with pytest.raises(ValueError):
        AttendanceRecord("S001", "2023/10/01", "Present")
    with pytest.raises(ValueError):
        AttendanceRecord("S001", "2023-10-01", "Late")


def test_add_student(attendance_manager):
    student = attendance_manager.add_student("S100", "Bob Jones", "bob@example.com")
    assert student.student_id == "S100"
    
    # Test duplicate student ID
    with pytest.raises(ValueError):
        attendance_manager.add_student("S100", "Another Bob", "bob2@example.com")


def test_mark_attendance_and_duplicates(attendance_manager):
    attendance_manager.add_student("S101", "Charlie Brown", "charlie@example.com")
    
    # Mark attendance
    rec = attendance_manager.mark_attendance("S101", "2023-11-01", "Present")
    assert rec.status == "PRESENT"

    # Prevent duplicate attendance on same date
    with pytest.raises(ValueError):
        attendance_manager.mark_attendance("S101", "2023-11-01", "Absent")

    # Non-existent student attendance
    with pytest.raises(ValueError):
        attendance_manager.mark_attendance("S999", "2023-11-01", "Present")


def test_attendance_percentage_and_low_filter(attendance_manager):
    attendance_manager.add_student("S200", "Student One", "one@example.com")
    attendance_manager.add_student("S201", "Student Two", "two@example.com")

    # Student 200: 3 presents, 1 absent -> 75%
    attendance_manager.mark_attendance("S200", "2023-10-01", "Present")
    attendance_manager.mark_attendance("S200", "2023-10-02", "Present")
    attendance_manager.mark_attendance("S200", "2023-10-03", "Present")
    attendance_manager.mark_attendance("S200", "2023-10-04", "Absent")
    
    assert attendance_manager.calculate_attendance_percentage("S200") == 75.0

    # Student 201: 1 present, 3 absents -> 25% (Below 75% threshold)
    attendance_manager.mark_attendance("S201", "2023-10-01", "Present")
    attendance_manager.mark_attendance("S201", "2023-10-02", "Absent")
    attendance_manager.mark_attendance("S201", "2023-10-03", "Absent")
    attendance_manager.mark_attendance("S201", "2023-10-04", "Absent")

    assert attendance_manager.calculate_attendance_percentage("S201") == 25.0

    low_attendance = attendance_manager.get_low_attendance_students(75.0)
    # Only Student 201 should be strictly below 75%
    assert len(low_attendance) == 1
    assert low_attendance[0]["student"].student_id == "S201"
