from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, case
from typing import Optional
from datetime import date
from app import schemas, models
from app.database import get_db

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

@router.get("/", response_model=schemas.DashboardStats)
def get_dashboard(
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    db: Session = Depends(get_db)
):
    # Performance optimization:
    # Instead of fetching all transactions and filtering/summing in Python (O(n) memory and time),
    # we perform the aggregation in the database using SQL SUM and CASE statements.
    # This significantly reduces data transfer and memory usage, especially for large datasets.

    query = db.query(
        func.sum(
            case((models.Transaction.type == models.TransactionType.INCOME, models.Transaction.amount), else_=0)
        ).label("total_income"),
        func.sum(
            case((models.Transaction.type == models.TransactionType.EXPENSE, models.Transaction.amount), else_=0)
        ).label("total_expenses")
    )

    if start_date:
        query = query.filter(models.Transaction.date >= start_date)
    if end_date:
        query = query.filter(models.Transaction.date <= end_date)

    result = query.first()

    total_income = result.total_income if result and result.total_income else 0.0
    total_expenses = result.total_expenses if result and result.total_expenses else 0.0

    # Group by category
    category_stats = db.query(
        models.Category.name,
        models.Transaction.type,
        func.sum(models.Transaction.amount).label('total')
    ).join(
        models.Transaction
    ).filter(
        models.Transaction.date >= start_date if start_date else True,
        models.Transaction.date <= end_date if end_date else True
    ).group_by(
        models.Category.name,
        models.Transaction.type
    ).all()

    by_category = [
        {"category": cat, "type": str(typ), "total": float(total)}
        for cat, typ, total in category_stats
    ]

    # Group by account
    account_stats = db.query(
        models.Account.name,
        models.Account.balance
    ).all()

    by_account = [
        {"account": name, "balance": float(balance)}
        for name, balance in account_stats
    ]

    return schemas.DashboardStats(
        total_income=total_income,
        total_expenses=total_expenses,
        net=total_income - total_expenses,
        by_category=by_category,
        by_account=by_account
    )
