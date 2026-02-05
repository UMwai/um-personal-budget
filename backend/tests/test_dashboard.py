import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from datetime import date
import sys
import os

# Ensure backend is in path
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from app.database import Base, get_db
from app.main import app
from app import models

# Setup in-memory database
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

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

def test_dashboard_stats():
    # Create test data
    db = TestingSessionLocal()

    # Create Account
    account = models.Account(name="Test Account", type=models.AccountType.CHECKING, balance=1000.0)
    db.add(account)
    db.commit()
    db.refresh(account)

    # Create Categories
    income_cat = models.Category(name="Salary", type=models.CategoryType.INCOME)
    expense_cat = models.Category(name="Food", type=models.CategoryType.EXPENSE)
    db.add(income_cat)
    db.add(expense_cat)
    db.commit()
    db.refresh(income_cat)
    db.refresh(expense_cat)

    # Create Transactions
    t1 = models.Transaction(
        date=date(2024, 1, 1),
        amount=1000.0,
        description="Paycheck",
        type=models.TransactionType.INCOME,
        category_id=income_cat.id,
        account_id=account.id
    )
    t2 = models.Transaction(
        date=date(2024, 1, 2),
        amount=200.0,
        description="Groceries",
        type=models.TransactionType.EXPENSE,
        category_id=expense_cat.id,
        account_id=account.id
    )
    t3 = models.Transaction(
        date=date(2024, 1, 3),
        amount=50.0,
        description="Dinner",
        type=models.TransactionType.EXPENSE,
        category_id=expense_cat.id,
        account_id=account.id
    )
    db.add_all([t1, t2, t3])
    db.commit()
    db.close()

    # Test Dashboard
    response = client.get("/dashboard")
    assert response.status_code == 200
    data = response.json()

    assert data["total_income"] == 1000.0
    assert data["total_expenses"] == 250.0
    assert data["net"] == 750.0

    # Test with Date Filter
    response = client.get("/dashboard?start_date=2024-01-02")
    assert response.status_code == 200
    data = response.json()

    assert data["total_income"] == 0.0 # t1 is on 1st
    assert data["total_expenses"] == 250.0 # t2 and t3 are >= 2nd
