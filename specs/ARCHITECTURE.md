# Personal Budget Tracker - System Architecture

## Overview

A privacy-first personal finance application with a decoupled frontend/backend architecture, designed for self-hosted deployment.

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
|         :3000                         :8000                      ./data/        |
|                                                                                   |
+-----------------------------------------------------------------------------------+
                                    Docker Compose
```

## Component Architecture

### Frontend (React + TypeScript)

```
frontend/
+-- src/
|   +-- App.tsx              # Main application component
|   +-- App.css              # Application styles
|   +-- index.css            # Global styles
|   +-- main.tsx             # Application entry point
|   +-- components/          # (Future) Reusable UI components
|   +-- hooks/               # (Future) Custom React hooks
|   +-- services/            # (Future) API service layer
|   +-- types/               # (Future) TypeScript interfaces
+-- public/                  # Static assets
+-- package.json             # Dependencies and scripts
+-- vite.config.ts           # Vite build configuration
+-- Dockerfile               # Multi-stage build container
+-- nginx.conf               # Production web server config
```

**Key Technologies**:
- React 19 with functional components and hooks
- TypeScript for type safety
- Vite for fast development and optimized builds
- Axios for HTTP requests
- Nginx for production serving

**State Management**:
- Local component state (useState)
- Future: Consider Zustand for global state as complexity grows

### Backend (FastAPI + Python)

```
backend/
+-- main.py                  # Application entry point + routes
|   +-- SQLAlchemy models    # Database models (Transaction)
|   +-- Pydantic schemas     # Request/response validation
|   +-- API routes           # REST endpoints
|   +-- CORS middleware      # Cross-origin configuration
+-- requirements.txt         # Python dependencies
+-- Dockerfile               # Backend container
```

**Key Technologies**:
- FastAPI for high-performance REST API
- SQLAlchemy ORM for database operations
- Pydantic for data validation
- Uvicorn ASGI server
- SQLite for data persistence

**API Design Principles**:
- RESTful resource naming
- JSON request/response format
- HTTP status codes for error handling
- OpenAPI/Swagger auto-documentation

### Database (SQLite)

**Current Schema**:

```sql
-- Transactions table
CREATE TABLE transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount DECIMAL(10,2) NOT NULL,
    category VARCHAR(100) NOT NULL,
    description VARCHAR(500),
    type VARCHAR(10) NOT NULL CHECK(type IN ('income', 'expense')),
    date DATETIME DEFAULT CURRENT_TIMESTAMP,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Index for common queries
CREATE INDEX idx_transactions_date ON transactions(date);
CREATE INDEX idx_transactions_category ON transactions(category);
CREATE INDEX idx_transactions_type ON transactions(type);
```

**Future Schema Additions**:

```sql
-- Budgets table (Phase 2)
CREATE TABLE budgets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category VARCHAR(100) NOT NULL UNIQUE,
    amount DECIMAL(10,2) NOT NULL,
    period VARCHAR(20) DEFAULT 'monthly',
    rollover BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Goals table (Phase 3)
CREATE TABLE goals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(200) NOT NULL,
    target_amount DECIMAL(10,2) NOT NULL,
    current_amount DECIMAL(10,2) DEFAULT 0,
    target_date DATE,
    category VARCHAR(50),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Recurring transactions (Phase 3)
CREATE TABLE recurring_transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount DECIMAL(10,2) NOT NULL,
    category VARCHAR(100) NOT NULL,
    description VARCHAR(500),
    type VARCHAR(10) NOT NULL,
    frequency VARCHAR(20) NOT NULL, -- daily, weekly, monthly, yearly
    next_date DATE NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

---

## API Architecture

### Endpoints

| Method | Endpoint | Description | Request Body | Response |
|--------|----------|-------------|--------------|----------|
| GET | /health | Health check | - | `{ "status": "ok" }` |
| POST | /transactions | Create transaction | TransactionCreate | Transaction |
| GET | /transactions | List transactions | Query params | Transaction[] |
| GET | /transactions/{id} | Get single transaction | - | Transaction |
| DELETE | /transactions/{id} | Delete transaction | - | `{ "deleted": true }` |
| GET | /summary | Get financial summary | - | Summary |
| GET | /categories | Get unique categories | - | string[] |

### Data Models

```typescript
// Frontend types (TypeScript)
interface Transaction {
  id: number;
  amount: number;
  category: string;
  description?: string;
  type: 'income' | 'expense';
  date: string;
}

interface TransactionCreate {
  amount: number;
  category: string;
  description?: string;
  type: 'income' | 'expense';
  date?: string;
}

interface Summary {
  total_income: number;
  total_expenses: number;
  balance: number;
  transaction_count: number;
}
```

```python
# Backend models (Python/Pydantic)
class TransactionBase(BaseModel):
    amount: float
    category: str
    description: Optional[str] = None
    type: Literal["income", "expense"]
    date: Optional[datetime] = None

class Transaction(TransactionBase):
    id: int
    created_at: datetime

class Summary(BaseModel):
    total_income: float
    total_expenses: float
    balance: float
    transaction_count: int
```

---

## Deployment Architecture

### Docker Compose Stack

```yaml
services:
  backend:
    build: ./backend
    ports: ["8000:8000"]
    volumes:
      - ./data:/app/data        # Persistent database
    environment:
      - DATABASE_URL=sqlite:///./data/budget.db

  frontend:
    build: ./frontend
    ports: ["3000:80"]
    environment:
      - VITE_API_URL=http://localhost:8000
    depends_on:
      - backend
```

### Production Deployment Options

**Option 1: Local Docker (Default)**
```
User Machine
+-- Docker Engine
    +-- backend container (port 8000)
    +-- frontend container (port 3000)
    +-- data volume (persistent storage)
```

**Option 2: VPS with Reverse Proxy**
```
VPS (Linux)
+-- Nginx (reverse proxy, SSL)
|   +-- / -> frontend:3000
|   +-- /api -> backend:8000
+-- Docker Compose
    +-- backend, frontend, data volume
```

**Option 3: Cloud Platform (Fly.io)**
```
Fly.io Region
+-- backend app (auto-scaled)
+-- frontend app (CDN-backed)
+-- volume (persistent storage)
```

---

## Security Considerations

### Current State (MVP - Personal Use)
- CORS configured for localhost
- No authentication (single-user assumption)
- SQLite file-based security

### Production Hardening (Future)
- [ ] HTTPS with proper SSL certificates
- [ ] Authentication (optional, JWT-based)
- [ ] CORS restriction to specific domains
- [ ] Input sanitization (already via Pydantic)
- [ ] Rate limiting on API endpoints
- [ ] Database encryption at rest
- [ ] Regular backup automation

---

## Data Flow

### Create Transaction Flow

```
1. User enters transaction in React form
2. Frontend validates input (client-side)
3. Axios POST to /transactions with JSON body
4. FastAPI receives request
5. Pydantic validates and parses data
6. SQLAlchemy creates database record
7. Database commits transaction
8. API returns created Transaction object
9. Frontend updates state with new transaction
10. UI re-renders with updated list
```

### Fetch Summary Flow

```
1. React component mounts or refresh triggered
2. Axios GET to /summary
3. FastAPI queries database with aggregations
4. SQLAlchemy executes SUM queries
5. API calculates balance (income - expenses)
6. Returns Summary object
7. Frontend displays totals in dashboard
```

---

## Error Handling

### Backend Error Handling

```python
# HTTP exceptions with appropriate status codes
from fastapi import HTTPException

# 400 - Bad Request (validation errors)
# 404 - Not Found
# 500 - Internal Server Error

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )
```

### Frontend Error Handling

```typescript
// API service with error handling
try {
  const response = await api.createTransaction(data);
  // Success handling
} catch (error) {
  if (axios.isAxiosError(error)) {
    // Handle API errors (display message to user)
  } else {
    // Handle unexpected errors
  }
}
```

---

## Performance Considerations

### Current Optimizations
- SQLite indices on frequently queried columns
- Vite production build with tree-shaking
- Nginx gzip compression
- Multi-stage Docker builds (smaller images)

### Future Optimizations
- React.memo for expensive components
- useMemo/useCallback for computed values
- Database query optimization for analytics
- Caching layer for summary calculations
- Lazy loading for transaction history

---

## Testing Strategy

### Backend Testing

```python
# pytest with FastAPI TestClient
from fastapi.testclient import TestClient

def test_create_transaction():
    response = client.post("/transactions", json={
        "amount": 100.00,
        "category": "Salary",
        "type": "income"
    })
    assert response.status_code == 200
```

### Frontend Testing

```typescript
// Vitest + React Testing Library
import { render, screen } from '@testing-library/react';
import App from './App';

test('renders transaction form', () => {
  render(<App />);
  expect(screen.getByText(/add transaction/i)).toBeInTheDocument();
});
```

---

## Monitoring & Observability

### Health Checks
- `/health` endpoint for container health
- Docker healthcheck configuration
- Deploy script status checks

### Logging (Future)
- Structured JSON logging
- Log levels (DEBUG, INFO, WARNING, ERROR)
- Log rotation for persistent deployments

### Metrics (Future)
- API request count and latency
- Database query performance
- Error rates by endpoint

---

**Last Updated**: 2024-12-30
**Architecture Version**: 1.0
