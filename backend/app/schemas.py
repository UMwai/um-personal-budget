from pydantic import BaseModel, Field
from datetime import date
from typing import Optional, List
from app.models import AccountType, TransactionType, CategoryType

# Account Schemas
class AccountBase(BaseModel):
    name: str
    type: AccountType
    balance: float = 0.0

class AccountCreate(AccountBase):
    pass

class AccountUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[AccountType] = None
    balance: Optional[float] = None

class Account(AccountBase):
    id: int

    class Config:
        from_attributes = True

# Category Schemas
class CategoryBase(BaseModel):
    name: str
    parent_id: Optional[int] = None
    type: CategoryType

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(BaseModel):
    name: Optional[str] = None
    parent_id: Optional[int] = None
    type: Optional[CategoryType] = None

class Category(CategoryBase):
    id: int

    class Config:
        from_attributes = True

# Transaction Schemas
class TransactionBase(BaseModel):
    date: date
    amount: float
    description: str
    type: TransactionType
    category_id: Optional[int] = None
    account_id: int

class TransactionCreate(TransactionBase):
    pass

class TransactionUpdate(BaseModel):
    date: Optional[date] = None
    amount: Optional[float] = None
    description: Optional[str] = None
    type: Optional[TransactionType] = None
    category_id: Optional[int] = None
    account_id: Optional[int] = None

class Transaction(TransactionBase):
    id: int
    account: Optional[Account] = None
    category: Optional[Category] = None

    class Config:
        from_attributes = True

# Budget Schemas
class BudgetBase(BaseModel):
    month: str  # Format: YYYY-MM
    category_id: int
    budgeted_amount: float

class BudgetCreate(BudgetBase):
    pass

class BudgetUpdate(BaseModel):
    month: Optional[str] = None
    category_id: Optional[int] = None
    budgeted_amount: Optional[float] = None

class Budget(BudgetBase):
    id: int

    class Config:
        from_attributes = True

# Dashboard Schema
class DashboardStats(BaseModel):
    total_income: float
    total_expenses: float
    net: float
    by_category: List[dict]
    by_account: List[dict]


class CategoryBreakdown(BaseModel):
    category: str
    amount: float
    percentage: float


class DailyCashFlow(BaseModel):
    date: str
    income: float
    expenses: float
    net: float


class MonthlyDetail(BaseModel):
    year: int
    month: int
    total_income: float
    total_expenses: float
    net_cash_flow: float
    expense_breakdown: List[CategoryBreakdown]
    income_breakdown: List[CategoryBreakdown]
    daily_cash_flow: List[DailyCashFlow]
