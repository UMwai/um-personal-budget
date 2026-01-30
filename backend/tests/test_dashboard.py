import sys
import os
import time
from datetime import date
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

# Ensure backend is in path
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from app.main import app
from app.database import get_db, Base
from app.models import Account, Category, Transaction, AccountType, TransactionType, CategoryType
from app import models

# Setup in-memory DB
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="module")
def client():
    # Reset DB
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    # Seed data
    db = TestingSessionLocal()

    # Create Account
    account = Account(name="Test Account", type=AccountType.CHECKING, balance=100000.0)
    db.add(account)
    db.commit()

    # Create Categories
    cat_income = Category(name="Income", type=CategoryType.INCOME)
    cat_expense = Category(name="Expense", type=CategoryType.EXPENSE)
    db.add(cat_income)
    db.add(cat_expense)
    db.commit()

    # Create Transactions
    # 2000 transactions to make the impact visible
    transactions = []
    for i in range(2000):
        t_type = TransactionType.INCOME if i % 2 == 0 else TransactionType.EXPENSE
        category = cat_income if t_type == TransactionType.INCOME else cat_expense
        transactions.append(Transaction(
            date=date(2023, 1, 1),
            amount=10.0,
            description=f"Transaction {i}",
            type=t_type,
            category_id=category.id,
            account_id=account.id
        ))

    db.add_all(transactions)
    db.commit()
    db.close()

    with TestClient(app) as c:
        yield c

def test_dashboard_correctness(client):
    response = client.get("/dashboard")
    assert response.status_code == 200
    data = response.json()

    # 1000 income * 10 = 10000
    # 1000 expense * 10 = 10000
    assert data["total_income"] == 10000.0
    assert data["total_expenses"] == 10000.0
    assert data["net"] == 0.0

    # Check by category
    assert len(data["by_category"]) == 2
    for item in data["by_category"]:
        if item["category"] == "Income":
            assert item["total"] == 10000.0
        elif item["category"] == "Expense":
            assert item["total"] == 10000.0

def test_dashboard_performance(client):
    start_time = time.time()
    for _ in range(50):
        response = client.get("/dashboard")
        assert response.status_code == 200
    end_time = time.time()

    duration = end_time - start_time
    print(f"\n[BENCHMARK] Total time for 50 requests: {duration:.4f}s")
    print(f"[BENCHMARK] Average time per request: {duration/50:.4f}s")
