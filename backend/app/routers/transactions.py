from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
from datetime import date
from app import schemas, models
from app.database import get_db

router = APIRouter(prefix="/transactions", tags=["transactions"])

@router.get("/", response_model=List[schemas.Transaction])
def get_transactions(
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    category_id: Optional[int] = None,
    account_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    # Optimization: Use joinedload to fetch related Account and Category in a single query
    # instead of N+1 queries when accessing these relationships.
    query = db.query(models.Transaction).options(
        joinedload(models.Transaction.category),
        joinedload(models.Transaction.account)
    )

    if start_date:
        query = query.filter(models.Transaction.date >= start_date)
    if end_date:
        query = query.filter(models.Transaction.date <= end_date)
    if category_id:
        query = query.filter(models.Transaction.category_id == category_id)
    if account_id:
        query = query.filter(models.Transaction.account_id == account_id)

    return query.order_by(models.Transaction.date.desc()).all()

@router.get("/{transaction_id}", response_model=schemas.Transaction)
def get_transaction(transaction_id: int, db: Session = Depends(get_db)):
    # Optimization: Eager load relationships to avoid separate queries
    transaction = db.query(models.Transaction).options(
        joinedload(models.Transaction.category),
        joinedload(models.Transaction.account)
    ).filter(models.Transaction.id == transaction_id).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return transaction

@router.post("/", response_model=schemas.Transaction)
def create_transaction(transaction: schemas.TransactionCreate, db: Session = Depends(get_db)):
    db_transaction = models.Transaction(**transaction.model_dump())
    db.add(db_transaction)

    # Update account balance
    account = db.query(models.Account).filter(models.Account.id == transaction.account_id).first()
    if account:
        if transaction.type == models.TransactionType.INCOME:
            account.balance += transaction.amount
        elif transaction.type == models.TransactionType.EXPENSE:
            account.balance -= transaction.amount

    db.commit()
    db.refresh(db_transaction)
    return db_transaction

@router.put("/{transaction_id}", response_model=schemas.Transaction)
def update_transaction(transaction_id: int, transaction: schemas.TransactionUpdate, db: Session = Depends(get_db)):
    db_transaction = db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()
    if not db_transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")

    # Revert old balance change
    old_account = db.query(models.Account).filter(models.Account.id == db_transaction.account_id).first()
    if old_account:
        if db_transaction.type == models.TransactionType.INCOME:
            old_account.balance -= db_transaction.amount
        elif db_transaction.type == models.TransactionType.EXPENSE:
            old_account.balance += db_transaction.amount

    update_data = transaction.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_transaction, key, value)

    # Apply new balance change
    new_account = db.query(models.Account).filter(models.Account.id == db_transaction.account_id).first()
    if new_account:
        if db_transaction.type == models.TransactionType.INCOME:
            new_account.balance += db_transaction.amount
        elif db_transaction.type == models.TransactionType.EXPENSE:
            new_account.balance -= db_transaction.amount

    db.commit()
    db.refresh(db_transaction)
    return db_transaction

@router.delete("/{transaction_id}")
def delete_transaction(transaction_id: int, db: Session = Depends(get_db)):
    db_transaction = db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()
    if not db_transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")

    # Revert balance change
    account = db.query(models.Account).filter(models.Account.id == db_transaction.account_id).first()
    if account:
        if db_transaction.type == models.TransactionType.INCOME:
            account.balance -= db_transaction.amount
        elif db_transaction.type == models.TransactionType.EXPENSE:
            account.balance += db_transaction.amount

    db.delete(db_transaction)
    db.commit()
    return {"message": "Transaction deleted"}
