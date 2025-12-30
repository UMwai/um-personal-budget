# Personal Budget Tracker - Feature Specifications

## Feature Overview

| Feature | Phase | Status | Priority |
|---------|-------|--------|----------|
| Transaction Management | 1 | Complete | High |
| Category Management | 1 | Complete | High |
| Financial Summary | 1 | Complete | High |
| Category Budgets | 2 | Planned | High |
| Budget Alerts | 2 | Planned | High |
| Monthly Reports | 2 | Planned | Medium |
| Savings Goals | 3 | Planned | High |
| Recurring Transactions | 3 | Planned | High |
| Spending Trends | 4 | Planned | Medium |
| Cash Flow Forecast | 4 | Planned | Medium |

---

## Phase 1 Features (Complete)

### F1.1: Transaction Entry

**Description**: Users can add income and expense transactions with category, amount, and optional description.

**User Interface**:
- Amount input (numeric, required)
- Category dropdown/input (text, required)
- Description textarea (text, optional)
- Type toggle (income/expense)
- Date picker (defaults to today)
- Submit button

**Business Rules**:
- Amount must be positive (> 0)
- Category is required (non-empty string)
- Type must be "income" or "expense"
- Date defaults to current timestamp if not provided

**API Endpoint**: `POST /transactions`

```json
// Request
{
  "amount": 50.00,
  "category": "Groceries",
  "description": "Weekly shopping",
  "type": "expense",
  "date": "2024-12-30T10:00:00Z"
}

// Response
{
  "id": 1,
  "amount": 50.00,
  "category": "Groceries",
  "description": "Weekly shopping",
  "type": "expense",
  "date": "2024-12-30T10:00:00Z",
  "created_at": "2024-12-30T10:00:00Z"
}
```

---

### F1.2: Transaction List

**Description**: Users can view all transactions with filtering and sorting options.

**User Interface**:
- Chronological list of transactions
- Color coding (green for income, red for expense)
- Category badges
- Delete button per transaction
- Filters: category, type, date range

**Business Rules**:
- Transactions sorted by date (newest first)
- Optional filtering by category, type, date range
- Pagination for large lists (future)

**API Endpoint**: `GET /transactions`

```
// Query Parameters
?category=Groceries
?type=expense
?start_date=2024-12-01
?end_date=2024-12-31
?skip=0
?limit=100
```

---

### F1.3: Financial Summary

**Description**: Dashboard showing total income, expenses, and balance.

**User Interface**:
- Summary cards:
  - Total Income (green)
  - Total Expenses (red)
  - Balance (blue, green if positive, red if negative)
- Transaction count

**Business Rules**:
- Balance = Total Income - Total Expenses
- All amounts formatted as currency
- Updates in real-time with transaction changes

**API Endpoint**: `GET /summary`

```json
// Response
{
  "total_income": 5000.00,
  "total_expenses": 3500.00,
  "balance": 1500.00,
  "transaction_count": 45
}
```

---

### F1.4: Category Management

**Description**: Users can organize transactions into categories.

**User Interface**:
- Category dropdown in transaction form
- Existing categories suggested as user types
- View all unique categories

**Business Rules**:
- Categories are created implicitly with transactions
- Case-insensitive comparison for suggestions
- No duplicate categories (normalized)

**API Endpoint**: `GET /categories`

```json
// Response
["Salary", "Groceries", "Utilities", "Entertainment", "Transport"]
```

---

## Phase 2 Features (Planned)

### F2.1: Category Budgets

**Description**: Users can set monthly spending limits for each category.

**User Interface**:
- Budget management page
- Per-category budget input
- Enable/disable per category
- Monthly period selection
- Rollover toggle

**Business Rules**:
- Budget applies to expense categories only
- Default period is monthly
- Rollover: unused budget carries to next month
- Budget must be positive amount

**API Endpoints**:

```
POST /budgets
{
  "category": "Groceries",
  "amount": 400.00,
  "period": "monthly",
  "rollover": false
}

GET /budgets
GET /budgets/{category}
PUT /budgets/{category}
DELETE /budgets/{category}
```

**Database Schema**:
```sql
CREATE TABLE budgets (
    id INTEGER PRIMARY KEY,
    category VARCHAR(100) UNIQUE NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    period VARCHAR(20) DEFAULT 'monthly',
    rollover BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

---

### F2.2: Budget Progress Tracking

**Description**: Visual indicators showing budget consumption per category.

**User Interface**:
- Progress bars per category
- Percentage spent display
- Color coding: green (<70%), yellow (70-90%), red (>90%)
- Remaining amount display

**Business Rules**:
- Progress = (Spent / Budget) * 100
- Update in real-time with transactions
- Only applies to budgeted categories

**API Endpoint**: `GET /budgets/progress`

```json
// Response
{
  "budgets": [
    {
      "category": "Groceries",
      "budget": 400.00,
      "spent": 280.00,
      "remaining": 120.00,
      "percentage": 70.0,
      "status": "on_track"
    }
  ],
  "period": "2024-12",
  "total_budgeted": 2000.00,
  "total_spent": 1400.00
}
```

---

### F2.3: Budget Alerts

**Description**: Notifications when approaching or exceeding budget limits.

**User Interface**:
- Alert banner in dashboard
- Alert list in notifications area
- Dismissible alerts
- Alert history

**Alert Thresholds**:
- Warning: 80% of budget spent
- Critical: 90% of budget spent
- Exceeded: 100%+ of budget spent

**Business Rules**:
- Alerts generated on transaction creation
- One alert per threshold per period
- Alerts can be dismissed but logged
- In-app notifications (no email initially)

**API Endpoint**: `GET /alerts`

```json
// Response
{
  "alerts": [
    {
      "id": 1,
      "category": "Dining",
      "type": "warning",
      "message": "You've spent 85% of your Dining budget",
      "created_at": "2024-12-28T15:00:00Z",
      "dismissed": false
    }
  ]
}
```

---

### F2.4: Monthly Reports

**Description**: Summary reports showing spending by category for a given month.

**User Interface**:
- Month selector
- Category breakdown table
- Pie chart visualization
- Comparison to budget
- Export to PDF/CSV

**Report Contents**:
- Total income and expenses
- Per-category spending
- Budget vs. actual comparison
- Top 5 largest expenses
- Month-over-month change

**API Endpoint**: `GET /reports/monthly?month=2024-12`

```json
// Response
{
  "period": "2024-12",
  "summary": {
    "income": 5000.00,
    "expenses": 3500.00,
    "balance": 1500.00,
    "savings_rate": 30.0
  },
  "by_category": [
    {
      "category": "Rent",
      "amount": 1500.00,
      "percentage": 42.8,
      "budget": 1500.00,
      "variance": 0
    }
  ],
  "top_expenses": [...],
  "vs_previous_month": {
    "income_change": 0,
    "expense_change": -5.2
  }
}
```

---

## Phase 3 Features (Planned)

### F3.1: Savings Goals

**Description**: Users can create and track progress toward savings goals.

**User Interface**:
- Goal creation form (name, target, deadline)
- Goal cards with progress visualization
- Contribution logging
- Goal completion celebration

**Goal Types**:
- Emergency Fund
- Vacation
- Major Purchase
- Investment
- Custom

**Business Rules**:
- Goals have target amount and optional deadline
- Progress calculated from contributions
- Projection based on average contribution rate
- Goals can be archived on completion

**API Endpoints**:

```
POST /goals
{
  "name": "Emergency Fund",
  "target_amount": 10000.00,
  "target_date": "2025-06-30",
  "category": "emergency_fund"
}

GET /goals
GET /goals/{id}
PUT /goals/{id}
DELETE /goals/{id}
POST /goals/{id}/contribute
{
  "amount": 500.00
}
```

---

### F3.2: Recurring Transactions

**Description**: Automatically create transactions on a schedule.

**User Interface**:
- Recurring transaction setup form
- Frequency selector (daily, weekly, monthly, yearly)
- Start date and optional end date
- Active/inactive toggle
- Upcoming schedule view

**Business Rules**:
- Transactions created on schedule automatically
- Skip weekends option for business days
- End date optional (runs indefinitely)
- Can be paused without deleting

**API Endpoints**:

```
POST /recurring
{
  "amount": 1500.00,
  "category": "Rent",
  "type": "expense",
  "frequency": "monthly",
  "day_of_month": 1,
  "description": "Monthly rent payment",
  "start_date": "2024-01-01"
}

GET /recurring
PUT /recurring/{id}
DELETE /recurring/{id}
POST /recurring/{id}/skip-next
```

---

## Phase 4 Features (Planned)

### F4.1: Spending Trends

**Description**: Visualize how spending patterns change over time.

**User Interface**:
- Line chart showing spending over time
- Category filter
- Time range selector (3m, 6m, 1y, all)
- Trend indicators (up/down arrows)

**Metrics**:
- Total spending per period
- Category spending over time
- Average daily/weekly spending
- Trend direction and percentage

**API Endpoint**: `GET /analytics/trends?period=6m&category=all`

---

### F4.2: Cash Flow Forecast

**Description**: Predict future balance based on recurring transactions and patterns.

**User Interface**:
- Forecast chart (30/60/90 days)
- Upcoming transactions list
- Balance projection
- Scenario modeling (what-if)

**Business Rules**:
- Uses recurring transactions as known future events
- Applies average spending patterns for unknowns
- Confidence intervals for projections
- Alerts for projected negative balance

**API Endpoint**: `GET /analytics/forecast?days=30`

```json
// Response
{
  "current_balance": 1500.00,
  "forecast": [
    {
      "date": "2024-12-31",
      "projected_balance": 1450.00,
      "confidence": 0.95
    },
    {
      "date": "2025-01-15",
      "projected_balance": 2800.00,
      "confidence": 0.85
    }
  ],
  "warnings": [
    {
      "date": "2025-01-05",
      "message": "Balance may drop below $500"
    }
  ]
}
```

---

## Non-Functional Requirements

### Performance
- API response time: < 200ms for all endpoints
- Page load time: < 2 seconds
- Support up to 10,000 transactions per user

### Security
- Input validation on all endpoints
- SQL injection prevention via ORM
- XSS prevention via React
- CORS configured appropriately

### Usability
- Mobile-responsive design
- Keyboard navigation support
- Clear error messages
- Loading states for async operations

### Accessibility
- WCAG 2.1 AA compliance
- Screen reader compatibility
- Color contrast ratios met
- Focus indicators visible

---

**Last Updated**: 2024-12-30
**Document Version**: 1.0
