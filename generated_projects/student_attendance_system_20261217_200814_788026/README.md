# Student Attendance Management System

A robust, modular Python console application designed to manage students, track daily attendance, compute attendance percentages, and highlight students falling below a specified attendance threshold.

## Features

1. **Add New Students**: Register students with a unique Student ID, Name, and Department.
2. **View All Students**: Display all registered students in a clean tabular format.
3. **Mark Attendance**: Record students as `Present` or `Absent` for any valid date (`YYYY-MM-DD`).
4. **Prevent Duplicates**: Automatically stops duplicate attendance entries for the same student on the same date.
5. **View Attendance History**: Check complete individual attendance logs.
6. **Calculate Percentage**: Dynamically calculate attendance percentage per student.
7. **Low Attendance Alert**: Filter and display students whose attendance falls below 75%.
8. **Persistent JSON Storage**: Saves all data locally in JSON files.

## Project Structure

```text
student_attendance_system/
│
├── attendance_system/
│   ├── __init__.py
│   ├── models.py
│   ├── storage.py
│   └── manager.py
│
├── tests/
│   └── test_main.py
│
├── main.py
└── README.md
```

## Installation & Running

Make sure you have Python 3.8+ installed.

1. Clone or download the project.
2. Navigate to the project directory.
3. Run the interactive application:

```bash
python main.py
```

## Running Tests

To run the test suite using `pytest`, install pytest if not already installed:

```bash
pip install pytest
pytest
```
