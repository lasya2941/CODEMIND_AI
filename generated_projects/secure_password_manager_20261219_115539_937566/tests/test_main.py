import os
import pytest
from password_manager.manager import PasswordManager
from password_manager.crypto import check_password_strength


@pytest.fixture
def py_manager():
    db_file = "test_vault.db"
    if os.path.exists(db_file):
        os.remove(db_file)
    mgr = PasswordManager(db_file)
    yield mgr
    if os.path.exists(db_file):
        os.remove(db_file)


def test_password_strength():
    res_weak = check_password_strength("abc")
    assert res_weak["score"] < 3

    res_strong = check_password_strength("Str0ng!Passw0rd")
    assert res_strong["score"] >= 4


def test_vault_initialization_and_unlock(py_manager):
    assert not py_manager.is_initialized()
    assert py_manager.initialize_vault("MasterSecret123!")
    assert py_manager.is_initialized()

    # Unlock with wrong password
    assert not py_manager.unlock_vault("WrongPassword")

    # Unlock with correct password
    assert py_manager.unlock_vault("MasterSecret123!")
    assert py_manager.fernet_key is not None


def test_crud_operations(py_manager):
    py_manager.initialize_vault("MasterSecret123!")
    py_manager.unlock_vault("MasterSecret123!")

    # Add entry
    assert py_manager.add_entry("GitHub", "user@example.com", "secret123")
    assert py_manager.add_entry("Google", "user@gmail.com", "googlepass")

    # View entries
    entries = py_manager.view_entries()
    assert len(entries) == 2
    services = [e["service"] for e in entries]
    assert "GitHub" in services
    assert "Google" in services

    # Search entries
    search_results = py_manager.search_entries("Git")
    assert len(search_results) == 1
    assert search_results[0]["service"] == "GitHub"
    assert search_results[0]["password"] == "secret123"

    # Update entry
    entry_id = search_results[0]["id"]
    assert py_manager.update_entry(entry_id, "GitHub-Updated", "user@example.com", "newsecret456")
    updated_entries = py_manager.search_entries("Updated")
    assert len(updated_entries) == 1
    assert updated_entries[0]["password"] == "newsecret456"

    # Delete entry
    assert py_manager.delete_entry(entry_id)
    final_entries = py_manager.view_entries()
    assert len(final_entries) == 1
    assert final_entries[0]["service"] == "Google"
