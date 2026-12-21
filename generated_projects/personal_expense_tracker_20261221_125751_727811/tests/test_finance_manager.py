import pytest
from database import DatabaseManager
from finance_manager import FinanceManager

@pytest.fixture
def finance_mgr(tmp_path):
    db_file = tmp_path / "test_finance.db"
    db = DatabaseManager(str(db_file))
    return FinanceManager(db)

def test_add_and_get_transaction(finance_mgr):
    finance_mgr.add_transaction("Income", 2500.0, "Salary", "2023-05-01", "May Salary")
    df = finance_mgr.get_all_transactions()
    assert len(df) == 1
    assert df.iloc[0]["amount"] == 2500.0
    assert df.iloc[0]["category"] == "Salary"

def test_edit_transaction(finance_mgr):
    finance_mgr.add_transaction("Expense", 50.0, "Food", "2023-05-02", "Lunch")
    df = finance_mgr.get_all_transactions()
    t_id = int(df.iloc[0]["id"])
    
    finance_mgr.edit_transaction(t_id, "Expense", 60.0, "Food", "2023-05-02", "Updated Lunch")
    df_updated = finance_mgr.get_all_transactions()
    assert df_updated.iloc[0]["amount"] == 60.0
    assert df_updated.iloc[0]["description"] == "Updated Lunch"

def test_delete_transaction(finance_mgr):
    finance_mgr.add_transaction("Expense", 20.0, "Transport", "2023-05-03", "Bus")
    df = finance_mgr.get_all_transactions()
    t_id = int(df.iloc[0]["id"])
    
    finance_mgr.delete_transaction(t_id)
    df_after = finance_mgr.get_all_transactions()
    assert len(df_after) == 0

def test_totals_and_reports(finance_mgr):
    finance_mgr.add_transaction(
        t_type="Income",
        amount=5000.0,
        category="Salary",
        date="2023-06-01",
        description="Salary"
    )
    finance_mgr.add_transaction(
        t_type="Expense",
        amount=1500.0,
        category="Rent",
        date="2023-06-05",
        description="June Rent"
    )
    
    totals = finance_mgr.get_totals()
    assert totals["income"] == 5000.0
    assert totals["expense"] == 1500.0
    assert totals["balance"] == 3500.0
    
    monthly_rep = finance_mgr.get_monthly_report(2023, 6)
    assert monthly_rep["income"] == 5000.0
    assert monthly_rep["expense"] == 1500.0
    assert monthly_rep["balance"] == 3500.0
    
    yearly_rep = finance_mgr.get_yearly_report(2023)
    assert yearly_rep["income"] == 5000.0
    assert yearly_rep["expense"] == 1500.0
    assert yearly_rep["balance"] == 3500.0
