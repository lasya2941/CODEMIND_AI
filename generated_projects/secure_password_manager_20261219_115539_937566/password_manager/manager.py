import os
from cryptography.fernet import Fernet
from password_manager.database import Database
from password_manager.crypto import derive_key


class PasswordManager:
    def __init__(self, db_path="vault.db"):
        self.db = Database(db_path)
        self.fernet_key = None

    def is_initialized(self) -> bool:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT value FROM metadata WHERE key = 'salt'")
        row = cursor.fetchone()
        conn.close()
        return row is not None

    def initialize_vault(self, master_password: str) -> bool:
        if self.is_initialized():
            return False
        salt = os.urandom(16)
        key = derive_key(master_password, salt)
        
        # Create a test token to verify master password later
        f = Fernet(key)
        test_token = f.encrypt(b"validator")

        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO metadata (key, value) VALUES (?, ?)", ("salt", salt))
        cursor.execute("INSERT INTO metadata (key, value) VALUES (?, ?)", ("validator", test_token))
        conn.commit()
        conn.close()
        return True

    def unlock_vault(self, master_password: str) -> bool:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT value FROM metadata WHERE key = 'salt'")
        salt_row = cursor.fetchone()
        cursor.execute("SELECT value FROM metadata WHERE key = 'validator'")
        val_row = cursor.fetchone()
        conn.close()

        if not salt_row or not val_row:
            return False

        salt = salt_row["value"]
        validator = val_row["value"]

        key = derive_key(master_password, salt)
        try:
            f = Fernet(key)
            decrypted = f.decrypt(validator)
            if decrypted == b"validator":
                self.fernet_key = key
                return True
        except Exception:
            pass
        return False

    def add_entry(self, service: str, username: str, password: str) -> bool:
        if not self.fernet_key:
            return False
        f = Fernet(self.fernet_key)
        encrypted_password = f.encrypt(password.encode())

        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO entries (service, username, password) VALUES (?, ?, ?)",
            (service, username, encrypted_password)
        )
        conn.commit()
        conn.close()
        return True

    def view_entries(self) -> list:
        if not self.fernet_key:
            return []
        f = Fernet(self.fernet_key)
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, service, username, password FROM entries")
        rows = cursor.fetchall()
        conn.close()

        entries = []
        for row in rows:
            try:
                decrypted_password = f.decrypt(row["password"]).decode()
            except Exception:
                decrypted_password = "[DECRYPTION ERROR]"
            entries.append({
                "id": row["id"],
                "service": row["service"],
                "username": row["username"],
                "password": decrypted_password
            })
        return entries

    def search_entries(self, query: str) -> list:
        all_entries = self.view_entries()
        results = [
            e for e in all_entries
            if query.lower() in e["service"].lower() or query.lower() in e["username"].lower()
        ]
        return results

    def update_entry(self, entry_id: int, service: str, username: str, password: str) -> bool:
        if not self.fernet_key:
            return False
        f = Fernet(self.fernet_key)
        encrypted_password = f.encrypt(password.encode())

        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE entries SET service = ?, username = ?, password = ? WHERE id = ?",
            (service, username, encrypted_password, entry_id)
        )
        conn.commit()
        conn.close()
        return cursor.rowcount > 0

    def delete_entry(self, entry_id: int) -> bool:
        if not self.fernet_key:
            return False
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM entries WHERE id = ?", (entry_id,))
        conn.commit()
        conn.close()
        return cursor.rowcount > 0
