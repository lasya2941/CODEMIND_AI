import sqlite3
import os
from typing import List, Tuple, Any, Optional

class DatabaseManager:
    def __init__(self, db_path: str = "finance.db") -> None:
        self.db_path = db_path
        self.initialize_database()

    def get_connection(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_path)

    def initialize_database(self) -> None:
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS transactions (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        type TEXT NOT NULL CHECK(type IN ('Income', 'Expense')),
                        amount REAL NOT NULL CHECK(amount > 0),
                        category TEXT NOT NULL,
                        date TEXT NOT NULL,
                        description TEXT
                    )
                ''')
                conn.commit()
        except sqlite3.Error as e:
            raise RuntimeError(f"Database initialization failed: {e}")

    def execute_query(self, query: str, params: Tuple[Any, ...] = ()) -> None:
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(query, params)
                conn.commit()
        except sqlite3.Error as e:
            raise RuntimeError(f"Database execution error: {e}")

    def fetch_all(self, query: str, params: Tuple[Any, ...] = ()) -> List[Tuple[Any, ...]]:
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(query, params)
                return cursor.fetchall()
        except sqlite3.Error as e:
            raise RuntimeError(f"Database fetch error: {e}")
