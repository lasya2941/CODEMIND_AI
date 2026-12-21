# Student Attendance Management System

A Python-based command-line application to manage student records and track their attendance.

## Features

1. **Add Student Details**: Add students with unique IDs, names, and departments.
2. **Mark Attendance**: Record daily attendance as Present (P) or Absent (A).
3. **View All Students**: List all registered students.
4. **Search Student by ID**: Look up specific student details quickly.
5. **Display Attendance Percentage**: Calculate and view the attendance percentage for each student.
6. **JSON Persistence**: Automatically save and load attendance records from a JSON file.

## Project Structure

- `student.py`: Defines the `Student` class containing individual student details and attendance calculations.
- `attendance_manager.py`: Manages the collection of students and file persistence (`AttendanceManager` class).
- `main.py`: The command-line user interface.
- `tests/test_main.py`: Comprehensive pytest test suite.

## Running the Application

To run the application, execute:

```bash
python main.py
```

## Running Tests

Make sure `pytest` is installed, then run:

```bash
pytest
```
