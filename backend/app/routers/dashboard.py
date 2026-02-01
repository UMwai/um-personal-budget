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
    # ⚡ Bolt Optimization: Use SQL aggregation instead of fetching all records
    # This avoids loading thousands of transaction objects into memory (O(n) -> O(1) memory)
    query = db.query(
        models.Transaction.type,
        func.sum(models.Transaction.amount)
    )

    if start_date:
        query = query.filter(models.Transaction.date >= start_date)
    if end_date:
        query = query.filter(models.Transaction.date <= end_date)

    totals = query.group_by(models.Transaction.type).all()

    # Map results: {TransactionType.INCOME: 1000.0, ...}
    totals_map = {t_type: (amount or 0.0) for t_type, amount in totals}

    total_income = totals_map.get(models.TransactionType.INCOME, 0.0)
    total_expenses = totals_map.get(models.TransactionType.EXPENSE, 0.0)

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
