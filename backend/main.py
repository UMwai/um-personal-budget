"""
Personal Budget API - Simple FastAPI backend for tracking income and expenses
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, date
from sqlalchemy import create_engine, Column, Integer, String, Float, Date, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# Database setup
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./budget.db")
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Database model
class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    description = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    category = Column(String, nullable=False)
    transaction_type = Column(String, nullable=False)  # 'income' or 'expense'
    transaction_date = Column(Date, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

# Create tables
Base.metadata.create_all(bind=engine)

# Pydantic models
class TransactionCreate(BaseModel):
    description: str
    amount: float
    category: str
    transaction_type: str
    transaction_date: date

class TransactionResponse(BaseModel):
    id: int
    description: str
    amount: float
    category: str
    transaction_type: str
    transaction_date: date
    created_at: datetime

    class Config:
        from_attributes = True

class SummaryResponse(BaseModel):
    total_income: float
    total_expenses: float
    balance: float
    transaction_count: int

# FastAPI app
app = FastAPI(title="Personal Budget API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For personal use, allow all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Personal Budget API", "status": "running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/transactions", response_model=TransactionResponse)
def create_transaction(transaction: TransactionCreate):
    """Create a new transaction"""
    db = SessionLocal()
    try:
        db_transaction = Transaction(**transaction.model_dump())
        db.add(db_transaction)
        db.commit()
        db.refresh(db_transaction)
        return db_transaction
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()

@app.get("/transactions", response_model=List[TransactionResponse])
def get_transactions(
    transaction_type: Optional[str] = None,
    category: Optional[str] = None,
    limit: int = 100
):
    """Get all transactions with optional filters"""
    db = SessionLocal()
    try:
        query = db.query(Transaction)

        if transaction_type:
            query = query.filter(Transaction.transaction_type == transaction_type)
        if category:
            query = query.filter(Transaction.category == category)

        transactions = query.order_by(Transaction.transaction_date.desc()).limit(limit).all()
        return transactions
    finally:
        db.close()

@app.get("/transactions/{transaction_id}", response_model=TransactionResponse)
def get_transaction(transaction_id: int):
    """Get a specific transaction by ID"""
    db = SessionLocal()
    try:
        transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
        if not transaction:
            raise HTTPException(status_code=404, detail="Transaction not found")
        return transaction
    finally:
        db.close()

@app.delete("/transactions/{transaction_id}")
def delete_transaction(transaction_id: int):
    """Delete a transaction"""
    db = SessionLocal()
    try:
        transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
        if not transaction:
            raise HTTPException(status_code=404, detail="Transaction not found")

        db.delete(transaction)
        db.commit()
        return {"message": "Transaction deleted successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()

@app.get("/summary", response_model=SummaryResponse)
def get_summary():
    """Get financial summary"""
    db = SessionLocal()
    try:
        income = db.query(Transaction).filter(Transaction.transaction_type == "income").all()
        expenses = db.query(Transaction).filter(Transaction.transaction_type == "expense").all()

        total_income = sum(t.amount for t in income)
        total_expenses = sum(t.amount for t in expenses)
        balance = total_income - total_expenses
        transaction_count = len(income) + len(expenses)

        return {
            "total_income": total_income,
            "total_expenses": total_expenses,
            "balance": balance,
            "transaction_count": transaction_count
        }
    finally:
        db.close()

@app.get("/categories")
def get_categories():
    """Get all unique categories"""
    db = SessionLocal()
    try:
        categories = db.query(Transaction.category).distinct().all()
        return {"categories": [c[0] for c in categories]}
    finally:
        db.close()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
