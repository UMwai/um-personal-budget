# Start Backend

Start the FastAPI backend server.

## Task: $ARGUMENTS

## Commands
```bash
cd /Users/waiyang/Desktop/repo/um-personal-budget/backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Key Files
- `backend/app/main.py` - FastAPI application
- `backend/app/models.py` - SQLAlchemy models
- `backend/app/routes/` - API endpoints

## API Endpoints
- `POST /transactions` - Add transaction
- `GET /transactions` - List transactions
- `GET /budget/summary` - Budget overview
- `GET /categories` - Expense categories

## Database
SQLite by default, PostgreSQL for production.

## Pre-Start
```bash
cd /Users/waiyang/Desktop/repo/um-personal-budget/backend
pip install -r requirements.txt
```

## Example Usage
- `/start-backend` - Start with hot reload
- `/start-backend --prod` - Production mode
