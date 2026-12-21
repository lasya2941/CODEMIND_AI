import pandas as pd
from datetime import datetime
from typing import List, Dict, Any, Optional
from database import DatabaseManager
from models import Transaction

class FinanceManager:
    def __init__(self, db_manager: DatabaseManager) -> None:
        self.db = db_manager

    def add_transaction(self, t_type: str, amount: float, category: str, date: str, description: str) -> None:
        transaction = Transaction(id=None, type=t_type, amount=amount, category=category, date=date, description=description)
        transaction.validate()
        query = '''
            INSERT INTO transactions (type, amount, category, date, description)
            VALUES (?, ?, ?, ?, ?)
        '''
        self.db.execute_query(query, (transaction.type, transaction.amount, transaction.category, transaction.date, transaction.description))

    def edit_transaction(self, t_id: int, t_type: str, amount: float, category: str, date: str, description: str) -> None:
        transaction = Transaction(id=t_id, type=t_type, amount=amount, category=category, date=date, description=description)
        transaction.validate()
        query = '''
            UPDATE transactions
            SET type = ?, amount = ?, category = ?, date = ?, description = ?
            WHERE id = ?
        '''
        self.db.execute_query(query, (transaction.type, transaction.amount, transaction.category, transaction.date, transaction.description, t_id))

    def delete_transaction(self, t_id: int) -> None:
        query = "DELETE FROM transactions WHERE id = ?"
        self.db.execute_query(query, (t_id,))

    def get_all_transactions(self) -> pd.DataFrame:
        query = "SELECT id, type, amount, category, date, description FROM transactions ORDER BY date DESC, id DESC"
        rows = self.db.fetch_all(query)
        df = pd.DataFrame(rows, columns=["id", "type", "amount", "category", "date", "description"])
        if not df.empty:
            df["amount"] = pd.to_numeric(df["amount"])
        return df

    def get_totals(self) -> Dict[str, float]:
        df = self.get_all_transactions()
        if df.empty:
            return {"income": 0.0, "expense": 0.0, "balance": 0.0}
        
        total_income = df[df["type"] == "Income"]["amount"].sum()
        total_expense = df[df["type"] == "Expense"]["amount"].sum()
        balance = total_income - total_expense
        return {
            "income": float(total_income),
            "expense": float(total_expense),
            "balance": float(balance)
        }

    def get_monthly_report(self, year: int, month: int) -> Dict[str, Any]:
        df = self.get_all_transactions()
        if df.empty:
            return {"income": 0.0, "expense": 0.0, "balance": 0.0, "transactions": pd.DataFrame()}
        
        df["date_parsed"] = pd.to_datetime(df["date"])
        filtered = df[(df["date_parsed"].dt.year == year) & (df["date_parsed"].dt.month == month)]
        
        total_income = filtered[filtered["type"] == "Income"]["amount"].sum()
        total_expense = filtered[filtered["type"] == "Expense"]["amount"].sum()
        
        return {
            "income": float(total_income),
            "expense": float(total_expense),
            "balance": float(total_income - total_expense),
            "transactions": filtered.drop(columns=["date_parsed"])
        }

    def get_yearly_report(self, year: int) -> Dict[str, Any]:
        df = self.get_all_transactions()
        if df.empty:
            return {"income": 0.0, "expense": 0.0, "balance": 0.0, "transactions": pd.DataFrame()}
        
        df["date_parsed"] = pd.to_datetime(df["date"])
        filtered = df[df["date_parsed"].dt.year == year]
        
        total_income = filtered[filtered["type"] == "Income"]["amount"].sum()
        total_expense = filtered[filtered["type"] == "Expense"]["amount"].sum()
        
        return {
            "income": float(total_income),
            "expense": float(total_expense),
            "balance": float(total_income - total_expense),
            "transactions": filtered.drop(columns=["date_parsed"])
        }
