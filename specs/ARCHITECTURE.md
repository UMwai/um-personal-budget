# Personal Budget Tracker - System Architecture

## Overview

A privacy-first personal finance application with a decoupled frontend/backend architecture, designed for self-hosted deployment. Supports multi-account tracking, hierarchical categories, budgeting, CSV import, and bank sync via SimpleFIN.

## System Diagram

```
                                    Personal Budget Tracker
+-----------------------------------------------------------------------------------+
|                                                                                   |
|   +------------------+          +------------------+          +---------------+   |
|   |                  |   HTTP   |                  |   SQL    |               |   |
|   |  React Frontend  | <------> |  FastAPI Backend | <------> |    SQLite     |   |
|   |  (Nginx/Vite)    |   REST   |  (Uvicorn)       |          |   Database    |   |
|   |                  |          |                  |          |               |   |
|   +------------------+          +------------------+          +---------------+   |
|         :3000                         :8000                      ./budget.db    |
|                                                                                   |
|                                  +------------------+                             |
|                                  |  SimpleFIN Bridge |  (Phase 3 - Bank Sync)     |
|                                  |  (External API)   |                             |
|                                  +------------------+                             |
|                                                                                   |
+-----------------------------------------------------------------------------------+
                                    Docker Compose
```

## Component Architecture

### Frontend (React + TypeScript)

```
frontend/
├── src/
│   ├── App.tsx                   # Root component with routing
│   ├── main.tsx                  # Application entry point
│   ├── api/                      # API service layer
│   │   ├── client.ts             # Axios HTTP client
│   │   ├── index.ts              # Re-exports
│   │   ├── accounts.ts           # Account API calls
│   │   ├── budgets.ts            # Budget API calls
│   │   ├── categories.ts         # Category API calls
│   │   ├── dashboard.ts          # Dashboard API calls
│   │   └── transactions.ts       # Transaction API calls
│   ├── components/               # Reusable UI components
│   │   ├── index.ts              # Re-exports
│   │   ├── Layout.tsx            # App shell with sidebar
│   │   ├── Sidebar.tsx           # Navigation sidebar
│   │   ├── StatCard.tsx          # Dashboard stat card
│   │   ├── TransactionTable.tsx  # Transaction list table
│   │   ├── TransactionModal.tsx  # Create/edit transaction
│   │   └── BudgetProgressCard.tsx# Budget progress display
│   ├── pages/                    # Route-level page components
│   │   ├── index.ts              # Re-exports
│   │   ├── Dashboard.tsx         # Financial overview
│   │   ├── Transactions.tsx      # Transaction management
│   │   ├── Accounts.tsx          # Account management
│   │   ├── Budgets.tsx           # Budget management
│   │   └── Categories.tsx        # Category management
│   └── types/                    # TypeScript interfaces
│       └── index.ts              # All type definitions
├── public/                       # Static assets
├── package.json                  # Dependencies and scripts
├── vite.config.ts                # Vite build configuration
├── Dockerfile                    # Multi-stage build container
└── nginx.conf                    # Production web server config
```

**Key Technologies**:
- React 19 with functional components and hooks
- TypeScript for type safety
- React Router for client-side routing
- TanStack React Query for server state management
- Vite for fast development and optimized builds
- Axios for HTTP requests
- Lucide React for icons
- Tailwind CSS for styling
- Nginx for production serving

**State Management**:
- TanStack React Query for server state (caching, refetching, mutations)
- Local component state (useState) for UI state

### Backend (FastAPI + Python)

```
backend/
├── app/
│   ├── __init__.py               # Package marker
│   ├── main.py                   # FastAPI app, CORS, router registration
│   ├── database.py               # SQLAlchemy engine, session, init_db
│   ├── models.py                 # SQLAlchemy ORM models
│   ├── schemas.py                # Pydantic request/response schemas
│   └── routers/                  # API route handlers
│       ├── __init__.py
│       ├── accounts.py           # /accounts CRUD
│       ├── categories.py         # /categories CRUD
│       ├── transactions.py       # /transactions CRUD + balance updates
│       ├── budgets.py            # /budgets CRUD
│       ├── dashboard.py          # /dashboard aggregation stats
│       └── import_csv.py         # /import/csv file upload
├── main.py                       # Legacy entry point (unused)
├── test_api.py                   # API tests
├── requirements.txt              # Python dependencies
└── Dockerfile                    # Backend container
```

**Key Technologies**:
- FastAPI for high-performance REST API
- SQLAlchemy ORM for database operations
- Pydantic v2 for data validation (model_dump, from_attributes)
- Uvicorn ASGI server
- SQLite for data persistence

**API Design Principles**:
- RESTful resource naming with router prefixes
- JSON request/response format
- HTTP status codes for error handling
- OpenAPI/Swagger auto-documentation at /docs
- Full CRUD (Create, Read, Update, Delete) for all resources

### Database (SQLite)

**Current Schema**:

```sql
-- Accounts table
CREATE TABLE accounts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR NOT NULL,
    type VARCHAR NOT NULL,  -- checking, savings, credit, investment
    balance FLOAT DEFAULT 0.0
);

-- Categories table (hierarchical)
CREATE TABLE categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR NOT NULL,
    parent_id INTEGER REFERENCES categories(id),  -- self-referential FK
    type VARCHAR NOT NULL  -- income, expense
);

-- Transactions table
CREATE TABLE transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date DATE NOT NULL,
    amount FLOAT NOT NULL,
    description VARCHAR NOT NULL,
    type VARCHAR NOT NULL,  -- income, expense, transfer
    category_id INTEGER REFERENCES categories(id),
    account_id INTEGER NOT NULL REFERENCES accounts(id)
);

-- Budgets table
CREATE TABLE budgets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    month VARCHAR NOT NULL,         -- Format: YYYY-MM
    category_id INTEGER NOT NULL REFERENCES categories(id),
    budgeted_amount FLOAT NOT NULL
);
```

**Planned Schema Additions**:

```sql
-- Recurring transactions (Phase 2)
CREATE TABLE recurring_transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount FLOAT NOT NULL,
    description VARCHAR,
    type VARCHAR NOT NULL,          -- income, expense, transfer
    category_id INTEGER REFERENCES categories(id),
    account_id INTEGER NOT NULL REFERENCES accounts(id),
    frequency VARCHAR NOT NULL,     -- daily, weekly, monthly, yearly
    day_of_month INTEGER,           -- 1-31, for monthly frequency
    day_of_week INTEGER,            -- 0-6, for weekly frequency
    next_date DATE NOT NULL,
    last_executed_date DATE,        -- prevents double-creation after restarts
    is_active BOOLEAN DEFAULT TRUE,
    start_date DATE NOT NULL,
    end_date DATE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Savings goals (Phase 2)
CREATE TABLE goals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR NOT NULL,
    target_amount FLOAT NOT NULL,
    current_amount FLOAT DEFAULT 0,
    target_date DATE,
    category VARCHAR(50),           -- emergency_fund, vacation, purchase, etc.
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Goal contributions (Phase 2)
CREATE TABLE goal_contributions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    goal_id INTEGER NOT NULL REFERENCES goals(id),
    amount FLOAT NOT NULL,
    date DATE NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Bank sync connections (Phase 3)
CREATE TABLE bank_connections (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    provider VARCHAR NOT NULL,       -- simplefin
    access_token_encrypted VARCHAR NOT NULL,
    account_id INTEGER REFERENCES accounts(id),
    last_synced_at DATETIME,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Sync log (Phase 3)
CREATE TABLE sync_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    connection_id INTEGER NOT NULL REFERENCES bank_connections(id),
    synced_at DATETIME NOT NULL,
    transactions_imported INTEGER DEFAULT 0,
    transactions_skipped INTEGER DEFAULT 0,
    status VARCHAR NOT NULL,         -- success, partial, error
    error_message VARCHAR,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Migration Strategy

SQLite doesn't support `ALTER TABLE` for all operations. Strategy:

1. **Development**: `Base.metadata.create_all()` handles new tables automatically
2. **Production schema changes**: Use Alembic for versioned migrations
3. **Breaking changes**: Export data → recreate schema → re-import
4. **Backup before migrate**: Always snapshot `budget.db` before schema changes

**TODO**: Add Alembic for proper migration management before Phase 2 begins.

---

## API Architecture

### Endpoints

| Method | Endpoint | Description | Request Body | Response |
|--------|----------|-------------|--------------|----------|
| GET | / | API info | - | `{ "message", "version" }` |
| GET | /health | Health check | - | `{ "status": "healthy" }` |
| **Accounts** |
| GET | /accounts | List accounts | - | Account[] |
| GET | /accounts/{id} | Get account | - | Account |
| POST | /accounts | Create account | AccountCreate | Account |
| PUT | /accounts/{id} | Update account | AccountUpdate | Account |
| DELETE | /accounts/{id} | Delete account | - | `{ "message" }` |
| **Categories** |
| GET | /categories | List categories | - | Category[] |
| GET | /categories/{id} | Get category | - | Category |
| POST | /categories | Create category | CategoryCreate | Category |
| PUT | /categories/{id} | Update category | CategoryUpdate | Category |
| DELETE | /categories/{id} | Delete category | - | `{ "message" }` |
| **Transactions** |
| GET | /transactions | List (filterable) | Query params | Transaction[] |
| GET | /transactions/{id} | Get transaction | - | Transaction |
| POST | /transactions | Create transaction | TransactionCreate | Transaction |
| PUT | /transactions/{id} | Update transaction | TransactionUpdate | Transaction |
| DELETE | /transactions/{id} | Delete transaction | - | `{ "message" }` |
| **Budgets** |
| GET | /budgets | List (by month) | ?month=YYYY-MM | Budget[] |
| GET | /budgets/{id} | Get budget | - | Budget |
| POST | /budgets | Create budget | BudgetCreate | Budget |
| PUT | /budgets/{id} | Update budget | BudgetUpdate | Budget |
| DELETE | /budgets/{id} | Delete budget | - | `{ "message" }` |
| **Dashboard** |
| GET | /dashboard | Aggregated stats | ?start_date&end_date | DashboardStats |
| **Import** |
| POST | /import/csv | Import CSV file | multipart/form-data | `{ "imported", "errors" }` |

### Transaction Query Parameters

```
GET /transactions?start_date=2025-01-01&end_date=2025-01-31&category_id=5&account_id=1
```

### Data Models

```python
# Enums
class AccountType(str, Enum):    # checking, savings, credit, investment
class TransactionType(str, Enum): # income, expense, transfer
class CategoryType(str, Enum):    # income, expense

# Models (SQLAlchemy)
Account:     id, name, type, balance → has many Transactions
Category:    id, name, parent_id, type → has many Transactions, Budgets (hierarchical)
Transaction: id, date, amount, description, type, category_id, account_id
Budget:      id, month, category_id, budgeted_amount

# Schemas (Pydantic) - each entity has Base, Create, Update, Response variants
# Update schemas use Optional fields for partial updates (PATCH semantics via PUT)
```

### Key Business Logic

**Transaction balance tracking**: Creating, updating, or deleting a transaction automatically adjusts the associated account balance. On update, the old balance change is reverted before applying the new one.

**CSV import**: Accepts `date,amount,description,category,type` format. Auto-creates categories that don't exist. Requires `account_id` parameter. Reports per-row errors without aborting the batch.

---

## Deployment Architecture

### Docker Compose Stack

```yaml
services:
  backend:
    build: ./backend
    ports: ["8000:8000"]
    volumes: ["./data:/app/data"]
    environment:
      - DATABASE_URL=sqlite:///./data/budget.db
    healthcheck: GET /health every 30s
    restart: unless-stopped

  frontend:
    build: ./frontend
    ports: ["3000:80"]
    environment:
      - VITE_API_URL=http://localhost:8000
    depends_on:
      backend: { condition: service_healthy }
    healthcheck: wget localhost/ every 30s
    restart: unless-stopped
```

### Production Deployment Options

**Option 1: Local Docker (Default)**
```
User Machine
├── Docker Engine
    ├── backend container (port 8000)
    ├── frontend container (port 3000)
    └── data volume (persistent storage)
```

**Option 2: VPS with Reverse Proxy**
```
VPS (Linux)
├── Nginx (reverse proxy, SSL)
│   ├── / → frontend:3000
│   └── /api → backend:8000
└── Docker Compose
    ├── backend, frontend, data volume
```

---

## Security Considerations

### Current State (Personal Use)
- CORS allows all origins (personal/localhost use)
- No authentication (single-user assumption)
- SQLite file-based access control
- Pydantic input validation on all endpoints
- SQLAlchemy ORM prevents SQL injection

### Production Hardening (Future)
- [ ] HTTPS with SSL certificates
- [ ] Optional JWT authentication (for shared hosting)
- [ ] CORS restriction to specific domains
- [ ] Rate limiting on API endpoints
- [ ] Database encryption at rest
- [ ] Automated backup scheduling
- [ ] Bank sync token encryption (required for Phase 3)

---

## Data Flow

### Create Transaction Flow

```
1. User fills form in TransactionModal component
2. React Query mutation calls POST /transactions
3. FastAPI receives request, Pydantic validates
4. SQLAlchemy creates Transaction record
5. Router adjusts Account.balance (+ for income, - for expense)
6. Database commits both changes atomically
7. API returns created Transaction
8. React Query invalidates transaction + dashboard caches
9. UI re-renders with updated data
```

### Bank Sync Flow (Phase 3 - SimpleFIN)

```
1. User obtains Setup Token from SimpleFIN Bridge
2. User pastes Setup Token into app settings
3. Backend exchanges Setup Token for Access Token (one-time)
4. Access Token encrypted and stored in bank_connections table
5. On sync trigger (manual or daily cron):
   a. Backend calls SimpleFIN API with Access Token
   b. Receives transaction data for linked accounts
   c. Deduplicates against existing transactions (by date + amount + description)
   d. Creates new Transaction records
   e. Updates Account balances
   f. Logs sync result in sync_log table
6. User can revoke access at any time via SimpleFIN dashboard
```

---

## Error Handling

### Backend
- HTTPException with appropriate status codes (400, 404, 500)
- Pydantic validation errors return 422 with field-level detail
- Global exception handler catches unexpected errors

### Frontend
- React Query handles loading/error/success states
- Axios interceptors for global error handling
- Per-component error boundaries (planned)

---

## Performance Considerations

### Current Optimizations
- SQLAlchemy creates indices via `index=True` on primary keys
- React Query caching (5-minute stale time)
- Vite production build with tree-shaking
- Nginx gzip compression
- Multi-stage Docker builds (smaller images)

### Future Optimizations
- Database indices on transaction.date, transaction.category_id, transaction.account_id
- React.memo for expensive list components
- Pagination for transaction list (currently loads all)
- Caching layer for dashboard aggregations
- Lazy loading for route-level code splitting

---

## Testing Strategy

### Backend Testing
```python
# pytest with FastAPI TestClient
from fastapi.testclient import TestClient

def test_create_transaction():
    response = client.post("/transactions", json={
        "date": "2025-01-15",
        "amount": 100.00,
        "description": "Test income",
        "type": "income",
        "account_id": 1
    })
    assert response.status_code == 200
```

### Frontend Testing
```typescript
// Vitest + React Testing Library
import { render, screen } from '@testing-library/react';

test('renders dashboard stats', () => {
  render(<Dashboard />);
  expect(screen.getByText(/total income/i)).toBeInTheDocument();
});
```

---

## Monitoring & Observability

### Health Checks
- `/health` endpoint for container health
- Docker healthcheck on both containers
- `depends_on: service_healthy` ensures startup order

### Logging (Future)
- Structured JSON logging
- Log levels (DEBUG, INFO, WARNING, ERROR)
- Log rotation for persistent deployments

---

**Last Updated**: 2026-02-09
**Architecture Version**: 2.0
