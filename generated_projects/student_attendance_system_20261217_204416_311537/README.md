# Student Attendance Management System

A robust, modular Python-based Student Attendance Management System designed to handle student registrations, mark daily attendance, calculate attendance percentages, and identify students falling below a 75% threshold.

## Project Structure

- `models.py`: Defines data structures for `Student` and `AttendanceRecord` along with strict validation.
- `storage.py`: Handles persistent JSON data reading and writing (`StorageManager`).
- `attendance.py`: Contains core business logic for managing students and attendance records (`AttendanceManager`).
- `main.py`: Command Line Interface (CLI) application.
- `tests/test_main.py`: Automated test suite using `pytest`.

## Features

1. Add new students with validation for ID, Name, and Email.
2. View all registered students in a formatted tabular list.
3. Mark daily attendance as Present or Absent.
4. Prevent duplicate attendance entries for the same student on the same date.
5. View individual attendance history.
6. Calculate precise attendance percentages.
7. Filter and identify students with attendance below 75%.

## Setup and Installation

1. Ensure you have Python 3.8+ installed.
2. Clone or download this project folder.
3. Install dependencies (specifically `pytest` for running tests):
   ```bash
   pip install pytest
   ```

## Usage Instructions

### Running the Application
Execute the interactive CLI menu by running:
```bash
python main.py
```
Follow the onscreen prompts to manage students and track attendance.

### Running Automated Tests
Run the test suite using `pytest` from the root project directory:
```bash
pytest
```
