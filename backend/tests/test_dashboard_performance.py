import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from datetime import date

from app.main import app
from app.database import get_db, Base
from app.models import Account, Category, Transaction, AccountType, TransactionType, CategoryType

# Setup in-memory database
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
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

@pytest.fixture
def db_session():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

def test_dashboard_stats_correctness(db_session):
    # Setup Data
    # 1. Create Account
    account = Account(name="Test Account", type=AccountType.CHECKING, balance=0.0)
    db_session.add(account)
    db_session.flush()

    # 2. Create Categories
    income_cat = Category(name="Job", type=CategoryType.INCOME)
    expense_cat = Category(name="Food", type=CategoryType.EXPENSE)
    db_session.add_all([income_cat, expense_cat])
    db_session.flush()

    # 3. Create Transactions
    # 50 Income transactions of $10 each = $500
    # 50 Expense transactions of $5 each = $250
    transactions = []
    for i in range(50):
        transactions.append(Transaction(
            date=date(2023, 1, 1),
            amount=10.0,
            description=f"Income {i}",
            type=TransactionType.INCOME,
            category_id=income_cat.id,
            account_id=account.id
        ))

    for i in range(50):
        transactions.append(Transaction(
            date=date(2023, 1, 1),
            amount=5.0,
            description=f"Expense {i}",
            type=TransactionType.EXPENSE,
            category_id=expense_cat.id,
            account_id=account.id
        ))

    db_session.add_all(transactions)
    db_session.commit()

    # Test Dashboard
    response = client.get("/dashboard")
    assert response.status_code == 200
    data = response.json()

    assert data["total_income"] == 500.0
    assert data["total_expenses"] == 250.0
    assert data["net"] == 250.0

def test_dashboard_stats_with_date_filter(db_session):
    # Setup Data
    account = Account(name="Test Account", type=AccountType.CHECKING, balance=0.0)
    db_session.add(account)
    db_session.flush()

    income_cat = Category(name="Job", type=CategoryType.INCOME)
    db_session.add(income_cat)
    db_session.flush()

    # Transaction in Jan
    t1 = Transaction(
        date=date(2023, 1, 15),
        amount=100.0,
        description="Jan Income",
        type=TransactionType.INCOME,
        category_id=income_cat.id,
        account_id=account.id
    )
    # Transaction in Feb
    t2 = Transaction(
        date=date(2023, 2, 15),
        amount=200.0,
        description="Feb Income",
        type=TransactionType.INCOME,
        category_id=income_cat.id,
        account_id=account.id
    )
    db_session.add_all([t1, t2])
    db_session.commit()

    # Filter for Jan
    response = client.get("/dashboard?start_date=2023-01-01&end_date=2023-01-31")
    assert response.status_code == 200
    data = response.json()
    assert data["total_income"] == 100.0

    # Filter for Feb
    response = client.get("/dashboard?start_date=2023-02-01&end_date=2023-02-28")
    assert response.status_code == 200
    data = response.json()
    assert data["total_income"] == 200.0
