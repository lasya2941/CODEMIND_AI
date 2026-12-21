import os
import pytest
from main import app, init_db, DB_NAME, get_db_connection

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    
    # Use a test database
    global DB_NAME
    import main
    main.DB_NAME = 'test_expenses.db'
    
    init_db()
    
    with app.test_client() as client:
        yield client
        
    if os.path.exists('test_expenses.db'):
        os.remove('test_expenses.db')

def test_index_page(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Student Expense Tracker' in response.data

def test_add_expense(client):
    response = client.post('/add', data={
        'title': 'Test Textbook',
        'amount': '45.50',
        'category': 'Books',
        'date': '2023-10-15'
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'Test Textbook' in response.data
    assert b'45.50' in response.data

def test_edit_and_update_expense(client):
    # Add first
    client.post('/add', data={
        'title': 'Old Title',
        'amount': '10.00',
        'category': 'Food',
        'date': '2023-10-10'
    }, follow_redirects=True)
    
    conn = get_db_connection()
    expense = conn.execute('SELECT id FROM expenses WHERE title = "Old Title"').fetchone()
    expense_id = expense['id']
    conn.close()
    
    # Get edit page
    response = client.get(f'/edit/{expense_id}')
    assert response.status_code == 200
    assert b'Old Title' in response.data
    
    # Update expense
    response = client.post(f'/update/{expense_id}', data={
        'title': 'New Title',
        'amount': '25.00',
        'category': 'Food',
        'date': '2023-10-11'
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'New Title' in response.data
    assert b'25.00' in response.data

def test_delete_expense(client):
    client.post('/add', data={
        'title': 'Delete Me',
        'amount': '5.00',
        'category': 'Other',
        'date': '2023-10-01'
    }, follow_redirects=True)
    
    conn = get_db_connection()
    expense = conn.execute('SELECT id FROM expenses WHERE title = "Delete Me"').fetchone()
    expense_id = expense['id']
    conn.close()
    
    response = client.post(f'/delete/{expense_id}', follow_redirects=True)
    assert response.status_code == 200
    assert b'Delete Me' not in response.data
