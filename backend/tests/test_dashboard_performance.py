import sys
import os
import time
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

# Add backend directory to path so we can import app
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.main import app
from app.database import Base, get_db
from app import models

# Use in-memory SQLite database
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

@pytest.fixture(scope="module")
def db_session():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()

    # Create necessary initial data
    # Account
    account = models.Account(name="Test Account", type=models.AccountType.CHECKING, balance=100000.0)
    db.add(account)
    db.commit()
    db.refresh(account)

    # Categories
    income_cat = models.Category(name="Salary", type=models.CategoryType.INCOME)
    expense_cat = models.Category(name="Food", type=models.CategoryType.EXPENSE)
    db.add(income_cat)
    db.add(expense_cat)
    db.commit()
    db.refresh(income_cat)
    db.refresh(expense_cat)

    # Create 2000 transactions
    transactions = []
    import datetime
    base_date = datetime.date(2024, 1, 1)

    print(f"Seeding 2000 transactions...")
    for i in range(2000):
        t_type = models.TransactionType.INCOME if i % 4 == 0 else models.TransactionType.EXPENSE
        amount = 100.0 if t_type == models.TransactionType.INCOME else 50.0
        cat_id = income_cat.id if t_type == models.TransactionType.INCOME else expense_cat.id

        transactions.append(models.Transaction(
            date=base_date + datetime.timedelta(days=i % 365),
            amount=amount,
            description=f"Transaction {i}",
            type=t_type,
            category_id=cat_id,
            account_id=account.id
        ))

    db.add_all(transactions)
    db.commit()

    yield db

    db.close()
    Base.metadata.drop_all(bind=engine)

def test_dashboard_performance(db_session):
    start_time = time.time()
    response = client.get("/dashboard")
    end_time = time.time()

    assert response.status_code == 200
    data = response.json()

    duration = end_time - start_time
    print(f"\nDashboard API call took: {duration:.4f} seconds")

    # Verify correctness
    # 2000 transactions. 500 income (100.0 each) -> 50000. 1500 expense (50.0 each) -> 75000.
    # Net: -25000.
    assert data["total_income"] == 50000.0
    assert data["total_expenses"] == 75000.0
    assert data["net"] == -25000.0
