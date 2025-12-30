# Quick Start Guide

## 1. Setup (First Time Only)

```bash
cd /Users/waiyang/Desktop/repo/um-personal-budget/backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## 2. Run the Server

Option A - Using the run script:
```bash
./run.sh
```

Option B - Manual:
```bash
source venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Server will start at: http://localhost:8000

API Documentation: http://localhost:8000/docs

## 3. Test the API

In a new terminal:
```bash
cd /Users/waiyang/Desktop/repo/um-personal-budget/backend
source venv/bin/activate
pip install requests  # If not already installed
python test_api.py
```

## 4. Import Sample Data

Using the interactive API docs (http://localhost:8000/docs):

1. Create an account first (POST /accounts)
2. Use POST /import/csv endpoint
3. Upload sample_transactions.csv
4. Provide the account_id from step 1

Or use curl:
```bash
# First create an account and note the ID
curl -X POST "http://localhost:8000/accounts" \
  -H "Content-Type: application/json" \
  -d '{"name": "Main Checking", "type": "checking", "balance": 5000}'

# Then import CSV (replace {account_id} with the ID from above)
curl -X POST "http://localhost:8000/import/csv?account_id=1" \
  -F "file=@sample_transactions.csv"
```

## 5. Example API Calls

### Get Dashboard Stats
```bash
curl http://localhost:8000/dashboard
```

### Get Transactions with Filters
```bash
# All transactions
curl http://localhost:8000/transactions

# Filter by date range
curl "http://localhost:8000/transactions?start_date=2024-01-01&end_date=2024-01-31"

# Filter by account
curl "http://localhost:8000/transactions?account_id=1"
```

### Create a Budget
```bash
curl -X POST "http://localhost:8000/budgets" \
  -H "Content-Type: application/json" \
  -d '{
    "month": "2024-01",
    "category_id": 1,
    "budgeted_amount": 500.00
  }'
```

## Database

SQLite database file: `budget.db` (auto-created on first run)

To reset the database, simply delete the file:
```bash
rm budget.db
```

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app entry point
│   ├── database.py          # SQLite connection setup
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas for validation
│   └── routers/             # API route handlers
│       ├── __init__.py
│       ├── accounts.py
│       ├── budgets.py
│       ├── categories.py
│       ├── dashboard.py
│       ├── import_csv.py
│       └── transactions.py
├── venv/                    # Virtual environment (ignored)
├── budget.db               # SQLite database (auto-created)
├── requirements.txt        # Python dependencies
├── run.sh                  # Quick start script
├── test_api.py            # API test script
└── sample_transactions.csv # Sample data for import
```

## Notes

- No authentication - this is for personal use only
- CORS enabled for all origins
- Database auto-initializes on startup
- Account balances update automatically with transactions
- All endpoints support standard CRUD operations
