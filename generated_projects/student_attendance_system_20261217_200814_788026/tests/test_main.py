import os
import pytest
from attendance_system.models import Student, AttendanceRecord
from attendance_system.storage import JSONStorage
from attendance_system.manager import AttendanceManager


@pytest.fixture
def temp_storage(tmp_path):
    student_file = tmp_path / "test_students.json"
    attendance_file = tmp_path / "test_attendance.json"
    return JSONStorage(
        student_file=str(student_file), attendance_file=str(attendance_file)
    )


@pytest.fixture
def manager(temp_storage):
    return AttendanceManager(storage=temp_storage)


def test_add_student(manager):
    student = manager.add_student("S001", "Alice Smith", "Computer Science")
    assert student.student_id == "S001"
    assert student.name == "Alice Smith"
    assert student.department == "Computer Science"

    students = manager.get_all_students()
    assert len(students) == 1
    assert students[0].student_id == "S001"


def test_add_duplicate_student(manager):
    manager.add_student("S001", "Alice Smith", "Computer Science")
    with pytest.raises(ValueError):
        manager.add_student("S001", "Another Alice", "Mathematics")


def test_invalid_student_fields():
    with pytest.raises(ValueError):
        Student("", "Alice", "CS")
    with pytest.raises(ValueError):
        Student("S002", "", "CS")
    with pytest.raises(ValueError):
        Student("S002", "Alice", "")


def test_mark_attendance(manager):
    manager.add_student("S001", "Alice Smith", "Computer Science")
    record = manager.mark_attendance(
        student_id="S001", date="2023-10-01", status="Present"
    )
    assert record.student_id == "S001"
    assert record.date == "2023-10-01"
    assert record.status == "Present"

    records = manager.get_student_attendance("S001")
    assert len(records) == 1


def test_duplicate_attendance_entry(manager):
    manager.add_student("S001", "Alice Smith", "Computer Science")
    manager.mark_attendance("S001", "2023-10-01", "Present")
    with pytest.raises(ValueError):
        manager.mark_attendance("S001", "2023-10-01", "Absent")


def test_invalid_attendance_date_or_status(manager):
    manager.add_student("S001", "Alice Smith", "Computer Science")
    with pytest.raises(ValueError):
        manager.mark_attendance("S001", "invalid-date", "Present")

    with pytest.raises(ValueError):
        manager.mark_attendance("S001", "2023-10-01", "Late")


def test_calculate_attendance_percentage(manager):
    manager.add_student("S001", "Alice Smith", "Computer Science")
    manager.mark_attendance("S001", "2023-10-01", "Present")
    manager.mark_attendance("S001", "2023-10-02", "Present")
    manager.mark_attendance("S001", "2023-10-03", "Absent")
    manager.mark_attendance("S001", "2023-10-04", "Absent")

    percentage = manager.calculate_attendance_percentage("S001")
    assert percentage == 50.0


def test_get_low_attendance_students(manager):
    # Student 1: 50% attendance (2 Present, 2 Absent)
    manager.add_student("S001", "Alice Smith", "Computer Science")
    manager.mark_attendance("S001", "2023-10-01", "Present")
    manager.mark_attendance("S001", "2023-10-02", "Present")
    manager.mark_attendance("S001", "2023-10-03", "Absent")
    manager.mark_attendance("S001", "2023-10-04", "Absent")

    # Student 2: 100% attendance (2 Present)
    manager.add_student("S002", "Bob Jones", "Mathematics")
    manager.mark_attendance("S002", "2023-10-01", "Present")
    manager.mark_attendance("S002", "2023-10-02", "Present")

    low_attendance = manager.get_low_attendance_students(75.0)
    assert len(low_attendance) == 1
    student, percentage, total = low_attendance[0]
    assert student.student_id == "S001"
    assert percentage == 50.0
    assert total == 4
