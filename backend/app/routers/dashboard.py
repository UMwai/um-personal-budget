from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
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
    # Calculate totals using database aggregation
    # Optimization: Use SQL aggregation instead of fetching all records to Python
    income_expense_stats = db.query(
        models.Transaction.type,
        func.sum(models.Transaction.amount)
    )

    if start_date:
        income_expense_stats = income_expense_stats.filter(models.Transaction.date >= start_date)
    if end_date:
        income_expense_stats = income_expense_stats.filter(models.Transaction.date <= end_date)

    stats_results = income_expense_stats.group_by(models.Transaction.type).all()

    total_income = 0.0
    total_expenses = 0.0

    for type_, amount in stats_results:
        if type_ == models.TransactionType.INCOME:
            total_income = amount or 0.0
        elif type_ == models.TransactionType.EXPENSE:
            total_expenses = amount or 0.0

    # Group by category
    cat_query = db.query(
        models.Category.name,
        models.Transaction.type,
        func.sum(models.Transaction.amount).label('total')
    ).join(
        models.Transaction
    )

    if start_date:
        cat_query = cat_query.filter(models.Transaction.date >= start_date)
    if end_date:
        cat_query = cat_query.filter(models.Transaction.date <= end_date)

    category_stats = cat_query.group_by(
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
