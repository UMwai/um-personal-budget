# Personal Budget Backend

Simple FastAPI backend for personal budgeting with SQLite database.

## Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn app.main:app --reload
```

Server runs at: http://localhost:8000

API docs at: http://localhost:8000/docs

## API Endpoints

### Accounts
- GET /accounts - List all accounts
- POST /accounts - Create account
- GET /accounts/{id} - Get account
- PUT /accounts/{id} - Update account
- DELETE /accounts/{id} - Delete account

### Categories
- GET /categories - List all categories
- POST /categories - Create category
- GET /categories/{id} - Get category
- PUT /categories/{id} - Update category
- DELETE /categories/{id} - Delete category

### Transactions
- GET /transactions - List transactions (supports filters: start_date, end_date, category_id, account_id)
- POST /transactions - Create transaction
- GET /transactions/{id} - Get transaction
- PUT /transactions/{id} - Update transaction
- DELETE /transactions/{id} - Delete transaction

### Budgets
- GET /budgets - List budgets (supports filter: month)
- POST /budgets - Create budget
- GET /budgets/{id} - Get budget
- PUT /budgets/{id} - Update budget
- DELETE /budgets/{id} - Delete budget

### Dashboard
- GET /dashboard - Get summary stats (supports filters: start_date, end_date)

### Import
- POST /import/csv - Import transactions from CSV (requires account_id param)

## CSV Import Format

```csv
date,amount,description,category,type
2024-01-01,50.00,Grocery shopping,Groceries,expense
2024-01-05,3000.00,Monthly salary,Salary,income
```

## Database

SQLite database file: `budget.db` (created automatically on first run)

## Models

- Account: name, type (checking/savings/credit/investment), balance
- Category: name, parent_id, type (income/expense)
- Transaction: date, amount, description, category_id, account_id, type (income/expense/transfer)
- Budget: month (YYYY-MM), category_id, budgeted_amount
