# Secure Password Manager

A Python-based command line password manager featuring secure client-side encryption, password strength evaluation, and complete CRUD operations backed by SQLite.

## Features

- **Master Password Protection**: Vault is encrypted using PBKDF2 key derivation and Fernet symmetric encryption.
- **Password Strength Checker**: Evaluate passwords against length, capitalization, numbers, and special characters.
- **Encrypted Storage**: Credentials are securely encrypted before being stored in SQLite.
- **Full CRUD Support**: Add, view, search, update, and delete stored password entries.

## Installation & Setup

1. Clone or download the project repository.
2. Install dependencies:
   ```bash
   pip install cryptography pytest
   ```

## Usage

Run the interactive CLI application:
```bash
python main.py
```

## Running Tests

Execute pytest to run the test suite:
```bash
pytest
```
