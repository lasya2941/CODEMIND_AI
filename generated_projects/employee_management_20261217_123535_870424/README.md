# Employee Management System

A robust, modular command-line Python application for managing employee records.

## Features

1. **Add Employee**: Record a new employee with ID, Name, Department, and Salary.
2. **View Employees**: List all currently stored employee records.
3. **Search Employee**: Search records dynamically by ID, Name, or Department.
4. **Update Salary**: Modify an existing employee's salary using their ID.
5. **Delete Employee**: Remove an employee record from the system securely.

## Project Structure

- `employee.py`: Defines the `Employee` model.
- `database.py`: Handles JSON file persistence operations.
- `manager.py`: Contains core business logic and validation rules.
- `main.py`: Provides the interactive command-line user interface.
- `tests/test_main.py`: Comprehensive unit tests covering all system operations.

## Running the Application

Execute the main program via terminal:

```bash
python main.py
```

## Running Tests

Execute unit tests via `pytest`:

```bash
pytest
```
