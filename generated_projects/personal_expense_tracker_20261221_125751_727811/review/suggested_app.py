import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import date
from database import DatabaseManager
from finance_manager import FinanceManager

st.set_page_config(page_title="Personal Expense Tracker", page_icon="💰", layout="wide")

@st.cache_resource
def get_finance_manager() -> FinanceManager:
    db = DatabaseManager("finance.db")
    return FinanceManager(db)

manager = get_finance_manager()

st.title("💰 Personal Expense Tracker")

# Sidebar Navigation
st.sidebar.title("Navigation")
choice = st.sidebar.radio("Go to", ["Dashboard", "Add Transaction", "Manage Transactions", "Reports", "Analytics"])

if choice == "Dashboard":
    st.header("Dashboard")
    totals = manager.get_totals()
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Income", f"${totals['income']:,.2f}")
    col2.metric("Total Expenses", f"${totals['expense']:,.2f}")
    col3.metric("Current Balance", f"${totals['balance']:,.2f}", delta=f"{totals['balance']:,.2f}")
    
    st.subheader("Recent Transactions")
    df = manager.get_all_transactions()
    if not df.empty:
        st.dataframe(df.head(10), use_container_width=True)
    else:
        st.info("No transactions recorded yet.")

elif choice == "Add Transaction":
    st.header("Add New Transaction")
    with st.form("add_transaction_form"):
        t_type = st.selectbox("Type", ["Expense", "Income"])
        amount = st.number_input("Amount", min_value=0.01, step=0.01, format="%.2f")
        
        default_categories = {
            "Expense": ["Food", "Rent", "Utilities", "Entertainment", "Transport", "Healthcare", "Other"],
            "Income": ["Salary", "Freelance", "Investments", "Gift", "Other"]
        }
        category = st.selectbox("Category", default_categories[t_type])
        trans_date = st.date_input("Date", value=date.today())
        description = st.text_input("Description")
        
        submitted = st.form_submit_button("Add Transaction")
        if submitted:
            try:
                if not category.strip():
                    raise ValueError("Category cannot be empty.")
                manager.add_transaction(t_type, amount, category.strip(), str(trans_date), description)
                st.success("Transaction added successfully!")
            except Exception as e:
                st.error(f"Error: {e}")

elif choice == "Manage Transactions":
    st.header("Manage Transactions (Edit / Delete)")
    df = manager.get_all_transactions()
    if df.empty:
        st.info("No transactions available to manage.")
    else:
        # Filters
        st.subheader("Filters")
        col_f1, col_f2 = st.columns(2)
        with col_f1:
            cat_filter = st.selectbox("Filter by Category", ["All"] + list(df["category"].unique()))
        with col_f2:
            type_filter = st.selectbox("Filter by Type", ["All", "Income", "Expense"])
            
        filtered_df = df.copy()
        if cat_filter != "All":
            filtered_df = filtered_df[filtered_df["category"] == cat_filter]
        if type_filter != "All":
            filtered_df = filtered_df[filtered_df["type"] == type_filter]
            
        st.dataframe(filtered_df, use_container_width=True)
        
        st.subheader("Edit or Delete Record")
        selected_id = st.selectbox("Select Transaction ID", options=filtered_df["id"].tolist() if not filtered_df.empty else [])
        
        if selected_id:
            row = df[df["id"] == selected_id].iloc[0]
            with st.form("edit_form"):
                e_type = st.selectbox("Type", ["Expense", "Income"], index=0 if row["type"] == "Expense" else 1)
                e_amount = st.number_input("Amount", value=float(row["amount"]), min_value=0.01, step=0.01)
                e_category = st.text_input("Category", value=str(row["category"]))
                e_date = st.date_input("Date", value=pd.to_datetime(row["date"]).date())
                e_desc = st.text_input("Description", value=str(row["description"]))
                
                col_e1, col_e2 = st.columns(2)
                update_btn = col_e1.form_submit_button("Update")
                delete_btn = col_e2.form_submit_button("Delete")
                
                if update_btn:
                    try:
                        if not e_category.strip():
                            raise ValueError("Category cannot be empty.")
                        manager.edit_transaction(int(selected_id), e_type, e_amount, e_category.strip(), str(e_date), e_desc)
                        st.success("Transaction updated successfully!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error: {e}")
                
                if delete_btn:
                    try:
                        manager.delete_transaction(int(selected_id))
                        st.success("Transaction deleted successfully!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error: {e}")

elif choice == "Reports":
    st.header("Financial Reports")
    report_type = st.selectbox("Report Type", ["Monthly", "Yearly"])
    
    if report_type == "Monthly":
        col_m1, col_m2 = st.columns(2)
        with col_m1:
            rep_year = st.number_input("Year", value=date.today().year, step=1)
        with col_m2:
            rep_month = st.selectbox("Month", list(range(1, 13)), index=date.today().month - 1)
            
        report = manager.get_monthly_report(int(rep_year), int(rep_month))
        st.subheader(f"Report for {rep_year}-{rep_month:02d}")
    else:
        rep_year = st.number_input("Year", value=date.today().year, step=1)
        report = manager.get_yearly_report(int(rep_year))
        st.subheader(f"Report for {rep_year}")
        
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Income", f"${report['income']:,.2f}")
    col2.metric("Total Expenses", f"${report['expense']:,.2f}")
    col3.metric("Net Balance", f"${report['balance']:,.2f}")
    
    st.subheader("Transactions in Period")
    rep_df = report["transactions"]
    if not rep_df.empty:
        st.dataframe(rep_df, use_container_width=True)
    else:
        st.info("No transactions found for this period.")

elif choice == "Analytics":
    st.header("Spending Analysis & Charts")
    df = manager.get_all_transactions()
    if df.empty:
        st.info("No data available for charts.")
    else:
        expense_df = df[df["type"] == "Expense"].copy()
        if expense_df.empty:
            st.info("No expense records available for analysis.")
        else:
            st.subheader("Expenses by Category")
            cat_grouped = expense_df.groupby("category")["amount"].sum()
            
            fig, ax = plt.subplots()
            cat_grouped.plot(kind="pie", autopct="%1.1f%%", ax=ax, startangle=90)
            ax.set_ylabel("")
            st.pyplot(fig)
            
            st.subheader("Monthly Expense Trend")
            expense_df["date_parsed"] = pd.to_datetime(expense_df["date"])
            monthly_trend = expense_df.groupby(expense_df["date_parsed"].dt.to_period("M"))["amount"].sum()
            monthly_trend.index = monthly_trend.index.astype(str)
            
            fig2, ax2 = plt.subplots()
            monthly_trend.plot(kind="bar", ax=ax2, color="salmon")
            ax2.set_ylabel("Amount ($)")
            ax2.set_xlabel("Month")
            st.pyplot(fig2)