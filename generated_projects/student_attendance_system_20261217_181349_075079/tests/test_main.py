import os
import pytest
from student import Student
from attendance_manager import AttendanceManager


@pytest.fixture
def temp_db(tmp_path):
    db_file = tmp_path / "test_attendance.json"
    return str(db_file)


def test_student_creation():
    s = Student("S001", "Alice Smith", "Computer Science")
    assert s.student_id == "S001"
    assert s.name == "Alice Smith"
    assert s.department == "Computer Science"
    assert s.attendance_records == []


def test_attendance_percentage():
    s = Student("S001", "Alice Smith", "Computer Science")
    assert s.get_attendance_percentage() == 0.0

    s.mark_attendance(True)
    s.mark_attendance(True)
    s.mark_attendance(False)
    s.mark_attendance(True)
    
    # 3 present out of 4 total = 75.0%
    assert s.get_attendance_percentage() == 75.0


def test_manager_add_student(temp_db):
    manager = AttendanceManager(storage_file=temp_db)
    manager.add_student("S001", "Bob Jones", "Mathematics")
    
    assert len(manager.get_all_students()) == 1
    student = manager.get_student("S001")
    assert student.name == "Bob Jones"


def test_manager_duplicate_student(temp_db):
    manager = AttendanceManager(storage_file=temp_db)
    manager.add_student("S001", "Bob Jones", "Mathematics")
    
    with pytest.raises(ValueError):
        manager.add_student("S001", "Another Bob", "Physics")


def test_manager_mark_attendance(temp_db):
    manager = AttendanceManager(storage_file=temp_db)
    manager.add_student("S001", "Charlie Brown", "Arts")
    manager.mark_attendance("S001", True)
    
    student = manager.get_student("S001")
    assert student.get_attendance_percentage() == 100.0


def test_manager_invalid_student_attendance(temp_db):
    manager = AttendanceManager(storage_file=temp_db)
    with pytest.raises(ValueError):
        manager.mark_attendance("NONEXISTENT", True)


def test_persistence(temp_db):
    manager1 = AttendanceManager(storage_file=temp_db)
    manager1.add_student("S002", "Diana Prince", "Physics")
    manager1.mark_attendance("S002", False)
    
    # Create a new manager pointing to the same file
    manager2 = AttendanceManager(storage_file=temp_db)
    student = manager2.get_student("S002")
    assert student.name == "Diana Prince"
    assert student.attendance_records == [False]
