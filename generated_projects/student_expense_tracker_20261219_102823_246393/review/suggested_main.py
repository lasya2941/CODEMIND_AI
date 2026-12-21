import sqlite3
from datetime import datetime
from flask import Flask, render_template_string, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'super_secret_student_key'
DB_NAME = 'expenses.db'

def get_db_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db() -> None:
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Student Expense Tracker</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    <style>
        body { background-color: #f8f9fa; }
        .card { border: none; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); }
        .stat-card { border-left: 4px solid #0d6efd; }
        .stat-card-monthly { border-left: 4px solid #198754; }
    </style>
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark bg-primary shadow-sm">
        <div class="container">
            <a class="navbar-brand fw-bold" href="/"><i class="fas fa-wallet me-2"></i>Student Expense Tracker</a>
        </div>
    </nav>

    <div class="container my-4">
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                    <div class="alert alert-{{ category }} alert-dismissible fade show" role="alert">
                        {{ message }}
                        <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
                    </div>
                {% endfor %}
            {% endif %}
        {% endwith %}

        <!-- Summary Cards -->
        <div class="row mb-4">
            <div class="col-md-6 mb-3 mb-md-0">
                <div class="card stat-card p-3">
                    <div class="card-body">
                        <h6 class="card-subtitle mb-2 text-muted">Total Expenses</h6>
                        <h2 class="card-title fw-bold text-primary">${{ "%.2f"|format(total_expenses) }}</h2>
                    </div>
                </div>
            </div>
            <div class="col-md-6">
                <div class="card stat-card-monthly p-3">
                    <div class="card-body">
                        <h6 class="card-subtitle mb-2 text-muted">This Month's Spending ({{ current_month_name }})</h6>
                        <h2 class="card-title fw-bold text-success">${{ "%.2f"|format(monthly_expenses) }}</h2>
                    </div>
                </div>
            </div>
        </div>

        <div class="row">
            <!-- Form Section -->
            <div class="col-lg-4 mb-4">
                <div class="card p-4">
                    <h4 class="mb-3 fw-bold">{% if edit_expense %}Edit Expense{% else %}Add New Expense{% endif %}</h4>
                    <form method="POST" action="{% if edit_expense %}/update/{{ edit_expense.id }}{% else %}/add{% endif %}">
                        <div class="mb-3">
                            <label for="title" class="form-label">Expense Title</label>
                            <input type="text" class="form-control" id="title" name="title" value="{{ edit_expense.title if edit_expense else '' }}" required>
                        </div>
                        <div class="mb-3">
                            <label for="amount" class="form-label">Amount ($)</label>
                            <input type="number" step="0.01" class="form-control" id="amount" name="amount" value="{{ edit_expense.amount if edit_expense else '' }}" required>
                        </div>
                        <div class="mb-3">
                            <label for="category" class="form-label">Category</label>
                            <select class="form-select" id="category" name="category" required>
                                {% set cats = ['Food', 'Tuition', 'Housing', 'Entertainment', 'Transport', 'Books', 'Other'] %}
                                {% for cat in cats %}
                                    <option value="{{ cat }}" {% if edit_expense and edit_expense.category == cat %}selected{% endif %}>{{ cat }}</option>
                                {% endfor %}
                            </select>
                        </div>
                        <div class="mb-3">
                            <label for="date" class="form-label">Date</label>
                            <input type="date" class="form-control" id="date" name="date" value="{{ edit_expense.date if edit_expense else default_date }}" required>
                        </div>
                        <button type="submit" class="btn btn-primary w-100 fw-bold">{% if edit_expense %}Update Expense{% else %}Add Expense{% endif %}</button>
                        {% if edit_expense %}
                            <a href="/" class="btn btn-secondary w-100 mt-2">Cancel</a>
                        {% endif %}
                    </form>
                </div>
            </div>

            <!-- Table Section -->
            <div class="col-lg-8">
                <div class="card p-4">
                    <h4 class="mb-3 fw-bold">Expense History</h4>
                    <div class="table-responsive">
                        <table class="table table-hover align-middle">
                            <thead class="table-light">
                                <tr>
                                    <th>Title</th>
                                    <th>Category</th>
                                    <th>Date</th>
                                    <th>Amount</th>
                                    <th class="text-end">Actions</th>
                                </tr>
                            </thead>
                            <tbody>
                                {% for expense in expenses %}
                                <tr>
                                    <td class="fw-semibold">{{ expense.title }}</td>
                                    <td><span class="badge bg-secondary">{{ expense.category }}</span></td>
                                    <td>{{ expense.date }}</td>
                                    <td class="fw-bold text-danger">${{ "%.2f"|format(expense.amount) }}</td>
                                    <td class="text-end">
                                        <a href="/edit/{{ expense.id }}" class="btn btn-sm btn-outline-primary"><i class="fas fa-edit"></i></a>
                                        <form action="/delete/{{ expense.id }}" method="POST" class="d-inline">
                                            <button type="submit" class="btn btn-sm btn-outline-danger" onclick="return confirm('Are you sure?')"><i class="fas fa-trash"></i></button>
                                        </form>
                                    </td>
                                </tr>
                                {% else %}
                                <tr>
                                    <td colspan="5" class="text-center text-muted py-4">No expenses recorded yet. Start by adding one!</td>
                                </tr>
                                {% endfor %}
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>
        </div>
    </div>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
"""

@app.route('/')
def index():
    conn = get_db_connection()
    expenses = conn.execute('SELECT * FROM expenses ORDER BY date DESC, id DESC').fetchall()
    
    total_expenses = conn.execute('SELECT SUM(amount) FROM expenses').fetchone()[0] or 0.0
    
    current_year_month = datetime.now().strftime('%Y-%m')
    monthly_expenses = conn.execute(
        'SELECT SUM(amount) FROM expenses WHERE strftime("%Y-%m", date) = ?',
        (current_year_month,)
    ).fetchone()[0] or 0.0
    
    conn.close()
    
    current_month_name = datetime.now().strftime('%B %Y')
    default_date = datetime.now().strftime('%Y-%m-%d')
    
    return render_template_string(
        HTML_TEMPLATE,
        expenses=expenses,
        total_expenses=total_expenses,
        monthly_expenses=monthly_expenses,
        current_month_name=current_month_name,
        default_date=default_date,
        edit_expense=None
    )

@app.route('/add', methods=['POST'])
def add_expense():
    title = request.form.get('title')
    amount = request.form.get('amount')
    category = request.form.get('category')
    date = request.form.get('date')
    
    if not title or not amount or not category or not date:
        flash('All fields are required!', 'danger')
        return redirect(url_for('index'))
        
    try:
        amount_val = float(amount)
        if amount_val < 0:
            raise ValueError("Amount cannot be negative.")
    except ValueError:
        flash('Invalid amount value!', 'danger')
        return redirect(url_for('index'))
        
    conn = get_db_connection()
    conn.execute('INSERT INTO expenses (title, amount, category, date) VALUES (?, ?, ?, ?)',
                 (title, amount_val, category, date))
    conn.commit()
    conn.close()
    
    flash('Expense added successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/edit/<int:id>')
def edit_expense_route(id: int):
    conn = get_db_connection()
    expense = conn.execute('SELECT * FROM expenses WHERE id = ?', (id,)).fetchone()
    expenses = conn.execute('SELECT * FROM expenses ORDER BY date DESC, id DESC').fetchall()
    total_expenses = conn.execute('SELECT SUM(amount) FROM expenses').fetchone()[0] or 0.0
    
    current_year_month = datetime.now().strftime('%Y-%m')
    monthly_expenses = conn.execute(
        'SELECT SUM(amount) FROM expenses WHERE strftime("%Y-%m", date) = ?',
        (current_year_month,)
    ).fetchone()[0] or 0.0
    conn.close()
    
    if not expense:
        flash('Expense not found!', 'danger')
        return redirect(url_for('index'))
        
    current_month_name = datetime.now().strftime('%B %Y')
    default_date = datetime.now().strftime('%Y-%m-%d')
    
    return render_template_string(
        HTML_TEMPLATE,
        expenses=expenses,
        total_expenses=total_expenses,
        monthly_expenses=monthly_expenses,
        current_month_name=current_month_name,
        default_date=default_date,
        edit_expense=expense
    )

@app.route('/update/<int:id>', methods=['POST'])
def update_expense(id: int):
    title = request.form.get('title')
    amount = request.form.get('amount')
    category = request.form.get('category')
    date = request.form.get('date')
    
    if not title or not amount or not category or not date:
        flash('All fields are required!', 'danger')
        return redirect(url_for('edit_expense_route', id=id))
        
    try:
        amount_val = float(amount)
        if amount_val < 0:
            raise ValueError("Amount cannot be negative.")
    except ValueError:
        flash('Invalid amount value!', 'danger')
        return redirect(url_for('edit_expense_route', id=id))
        
    conn = get_db_connection()
    conn.execute('UPDATE expenses SET title = ?, amount = ?, category = ?, date = ? WHERE id = ?',
                 (title, amount_val, category, date, id))
    conn.commit()
    conn.close()
    
    flash('Expense updated successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/delete/<int:id>', methods=['POST'])
def delete_expense(id: int):
    conn = get_db_connection()
    conn.execute('DELETE FROM expenses WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    
    flash('Expense deleted successfully!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)