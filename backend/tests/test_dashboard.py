import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from datetime import date

# Import app.main
from app.main import app
from app.database import Base, get_db
from app.models import Transaction, Account, Category, TransactionType, AccountType, CategoryType

# Setup in-memory test DB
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
def setup_db():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()

    # Create test data
    account = Account(name="Test Account", type=AccountType.CHECKING, balance=1000)
    db.add(account)
    db.flush()

    category_inc = Category(name="Income Cat", type=CategoryType.INCOME)
    category_exp = Category(name="Expense Cat", type=CategoryType.EXPENSE)
    db.add(category_inc)
    db.add(category_exp)
    db.flush()

    # Add transactions
    t1 = Transaction(
        date=date(2024, 1, 1),
        amount=100.0,
        description="Income 1",
        type=TransactionType.INCOME,
        category_id=category_inc.id,
        account_id=account.id
    )
    t2 = Transaction(
        date=date(2024, 1, 2),
        amount=50.0,
        description="Expense 1",
        type=TransactionType.EXPENSE,
        category_id=category_exp.id,
        account_id=account.id
    )
    t3 = Transaction(
        date=date(2024, 1, 3),
        amount=25.0,
        description="Expense 2",
        type=TransactionType.EXPENSE,
        category_id=category_exp.id,
        account_id=account.id
    )

    db.add_all([t1, t2, t3])
    db.commit()
    db.close()

    yield

    Base.metadata.drop_all(bind=engine)

def test_get_dashboard(setup_db):
    response = client.get("/dashboard/")
    assert response.status_code == 200
    data = response.json()

    assert data["total_income"] == 100.0
    assert data["total_expenses"] == 75.0
    assert data["net"] == 25.0

def test_get_dashboard_with_filters(setup_db):
    # Filter to include only Jan 2 (Expense 1: 50.0)
    response = client.get("/dashboard/?start_date=2024-01-02&end_date=2024-01-02")
    assert response.status_code == 200
    data = response.json()

    assert data["total_income"] == 0.0
    assert data["total_expenses"] == 50.0
