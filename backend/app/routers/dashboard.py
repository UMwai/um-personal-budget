from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, extract
from typing import Optional
from datetime import date
import calendar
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


@router.get("/monthly-detail", response_model=schemas.MonthlyDetail)
def get_monthly_detail(
    year: int = Query(..., ge=2020, le=2030),
    month: int = Query(..., ge=1, le=12),
    db: Session = Depends(get_db)
):
    start = date(year, month, 1)
    last_day = calendar.monthrange(year, month)[1]
    end = date(year, month, last_day)

    transactions = db.query(models.Transaction).filter(
        models.Transaction.date >= start,
        models.Transaction.date <= end
    ).all()

    total_income = sum(t.amount for t in transactions if t.type == models.TransactionType.INCOME)
    total_expenses = sum(t.amount for t in transactions if t.type == models.TransactionType.EXPENSE)

    # Expense breakdown by category
    expense_by_cat = db.query(
        models.Category.name,
        func.sum(models.Transaction.amount).label('total')
    ).join(
        models.Transaction
    ).filter(
        models.Transaction.date >= start,
        models.Transaction.date <= end,
        models.Transaction.type == models.TransactionType.EXPENSE
    ).group_by(models.Category.name).all()

    expense_breakdown = []
    for cat_name, total in expense_by_cat:
        pct = (float(total) / total_expenses * 100) if total_expenses > 0 else 0
        expense_breakdown.append(schemas.CategoryBreakdown(
            category=cat_name, amount=float(total), percentage=round(pct, 1)
        ))
    expense_breakdown.sort(key=lambda x: x.amount, reverse=True)

    # Income breakdown by category
    income_by_cat = db.query(
        models.Category.name,
        func.sum(models.Transaction.amount).label('total')
    ).join(
        models.Transaction
    ).filter(
        models.Transaction.date >= start,
        models.Transaction.date <= end,
        models.Transaction.type == models.TransactionType.INCOME
    ).group_by(models.Category.name).all()

    income_breakdown = []
    for cat_name, total in income_by_cat:
        pct = (float(total) / total_income * 100) if total_income > 0 else 0
        income_breakdown.append(schemas.CategoryBreakdown(
            category=cat_name, amount=float(total), percentage=round(pct, 1)
        ))
    income_breakdown.sort(key=lambda x: x.amount, reverse=True)

    # Daily cash flow
    daily_data: dict[int, dict] = {}
    for day in range(1, last_day + 1):
        daily_data[day] = {"income": 0.0, "expenses": 0.0}

    for t in transactions:
        day = t.date.day
        if t.type == models.TransactionType.INCOME:
            daily_data[day]["income"] += t.amount
        elif t.type == models.TransactionType.EXPENSE:
            daily_data[day]["expenses"] += t.amount

    daily_cash_flow = [
        schemas.DailyCashFlow(
            date=f"{year}-{month:02d}-{day:02d}",
            income=round(vals["income"], 2),
            expenses=round(vals["expenses"], 2),
            net=round(vals["income"] - vals["expenses"], 2)
        )
        for day, vals in sorted(daily_data.items())
    ]

    return schemas.MonthlyDetail(
        year=year,
        month=month,
        total_income=round(total_income, 2),
        total_expenses=round(total_expenses, 2),
        net_cash_flow=round(total_income - total_expenses, 2),
        expense_breakdown=expense_breakdown,
        income_breakdown=income_breakdown,
        daily_cash_flow=daily_cash_flow
    )
