# Migrate Database

Run database migrations for the budget application.

## Task: $ARGUMENTS

## Commands

### Create Migration
```bash
cd /Users/waiyang/Desktop/repo/um-personal-budget/backend
alembic revision --autogenerate -m "$ARGUMENTS"
```

### Run Migrations
```bash
cd /Users/waiyang/Desktop/repo/um-personal-budget/backend
alembic upgrade head
```

### Rollback
```bash
cd /Users/waiyang/Desktop/repo/um-personal-budget/backend
alembic downgrade -1
```

## Key Files
- `backend/app/models.py` - SQLAlchemy models
- `backend/alembic/` - Migration scripts
- `backend/alembic.ini` - Alembic configuration

## Models
- `Transaction` - Income/expense records
- `Category` - Expense categories
- `Budget` - Budget limits per category

## Example Usage
- `/migrate-db "add recurring transactions"` - Create migration
- `/migrate-db upgrade` - Apply migrations
- `/migrate-db rollback` - Rollback one step
