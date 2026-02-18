# Personal Budget Tracker - Feature Specifications

## Feature Overview

| Feature | Phase | Status | Priority |
|---------|-------|--------|----------|
| Account Management | 1 | Complete | High |
| Category Management (hierarchical) | 1 | Complete | High |
| Transaction CRUD + Balance Tracking | 1 | Complete | High |
| Financial Dashboard | 1 | Complete | High |
| CSV Import | 1 | Complete | Medium |
| Monthly Budgets | 1 | Complete | High |
| Budget Progress & Alerts | 2 | Planned | High |
| Recurring Transactions | 2 | Planned | High |
| Savings Goals | 2 | Planned | High |
| Transaction Search & Pagination | 2 | Planned | Medium |
| SimpleFIN Bank Sync | 3 | Planned | High |
| OFX/QFX File Import | 3 | Planned | Medium |
| Spending Trends | 4 | Planned | Medium |
| Cash Flow Forecast | 4 | Planned | Medium |
| Report Export (PDF/CSV) | 4 | Planned | Medium |

---

## Phase 1 Features (Complete)

### F1.1: Account Management

**Description**: Users can create and manage multiple financial accounts (checking, savings, credit, investment) with tracked balances.

**User Interface**:
- Accounts page with list of all accounts
- Create account form (name, type, initial balance)
- Edit account details
- Delete account
- Account type icons/badges

**Business Rules**:
- Account types: checking, savings, credit, investment
- Balance updates automatically when transactions are created/edited/deleted
- Account is required for every transaction
- Deleting an account with transactions should warn the user

**API Endpoints**:

```
GET    /accounts          → Account[]
GET    /accounts/{id}     → Account
POST   /accounts          → Account
PUT    /accounts/{id}     → Account
DELETE /accounts/{id}     → { "message" }
```

**Database Model**:
```python
Account: id, name, type (AccountType enum), balance (float)
  → has many: transactions
```

---

### F1.2: Category Management

**Description**: Users can organize transactions into hierarchical categories with income/expense typing.

**User Interface**:
- Categories page with tree view
- Create category (name, type, optional parent)
- Edit category
- Delete category
- Color coding by type (income = green, expense = red)

**Business Rules**:
- Categories have a type: income or expense
- Categories support parent-child hierarchy (parent_id FK)
- Category is optional on transactions (category_id nullable)
- Deleting a category with transactions should warn the user

**API Endpoints**:

```
GET    /categories          → Category[]
GET    /categories/{id}     → Category
POST   /categories          → Category
PUT    /categories/{id}     → Category
DELETE /categories/{id}     → { "message" }
```

**Database Model**:
```python
Category: id, name, parent_id (self-FK, nullable), type (CategoryType enum)
  → has many: transactions, budgets
  → belongs to: parent Category (optional)
```

---

### F1.3: Transaction Management

**Description**: Users can create, read, update, and delete transactions. Each transaction belongs to an account and optionally a category. Account balances update automatically.

**User Interface**:
- Transaction list page with table view
- Transaction modal for create/edit
- Fields: date, amount, description, type, category, account
- Color coding: green (income), red (expense), blue (transfer)
- Filter by: date range, category, account
- Delete with confirmation

**Business Rules**:
- Transaction types: income, expense, transfer
- Amount must be positive (> 0)
- Account is required, category is optional
- Date is required (no default)
- Creating a transaction adjusts account balance (+income, -expense)
- Updating a transaction reverts old balance change, applies new one
- Deleting a transaction reverts the balance change
- Transactions sorted by date descending

**API Endpoints**:

```
GET    /transactions                → Transaction[]
       ?start_date=YYYY-MM-DD
       &end_date=YYYY-MM-DD
       &category_id=int
       &account_id=int
GET    /transactions/{id}           → Transaction
POST   /transactions                → Transaction
PUT    /transactions/{id}           → Transaction
DELETE /transactions/{id}           → { "message" }
```

**Request/Response**:

```json
// POST /transactions
{
  "date": "2025-01-15",
  "amount": 50.00,
  "description": "Weekly groceries",
  "type": "expense",
  "category_id": 3,
  "account_id": 1
}

// Response
{
  "id": 1,
  "date": "2025-01-15",
  "amount": 50.00,
  "description": "Weekly groceries",
  "type": "expense",
  "category_id": 3,
  "account_id": 1
}
```

---

### F1.4: Financial Dashboard

**Description**: Aggregated financial overview showing totals, category breakdowns, and account summaries.

**User Interface**:
- Stat cards: Total Income, Total Expenses, Net (income - expenses)
- Category breakdown: spending per category with type
- Account summary: name and balance per account
- Date range filter (start_date, end_date)

**Business Rules**:
- Total Income = sum of all income transactions in period
- Total Expenses = sum of all expense transactions in period
- Net = Total Income - Total Expenses
- By-category aggregation via SQL GROUP BY
- By-account shows current balance (not period-specific)

**API Endpoint**: `GET /dashboard?start_date=2025-01-01&end_date=2025-01-31`

```json
{
  "total_income": 5000.00,
  "total_expenses": 3500.00,
  "net": 1500.00,
  "by_category": [
    { "category": "Rent", "type": "expense", "total": 1500.00 }
  ],
  "by_account": [
    { "account": "Checking", "balance": 2500.00 }
  ]
}
```

---

### F1.5: CSV Import

**Description**: Bulk import transactions from CSV files, with auto-category creation.

**User Interface**:
- Import button on transactions page
- File upload (CSV only)
- Account selector (required)
- Import results: count imported, list of errors

**Expected CSV Format**:
```
date,amount,description,category,type
2025-01-15,50.00,Weekly groceries,Groceries,expense
2025-01-01,5000.00,January salary,Salary,income
```

**Business Rules**:
- File must be .csv
- Account ID is required
- Date format: YYYY-MM-DD
- Type: income, expense, or transfer
- If category doesn't exist, it's auto-created with matching type
- Each row is processed independently; errors don't abort the batch
- Account balance updated for each successfully imported transaction

**API Endpoint**: `POST /import/csv` (multipart/form-data)

```json
// Response
{
  "imported": 45,
  "errors": ["Row 12: invalid date format"]
}
```

---

### F1.6: Monthly Budgets

**Description**: Set spending limits per category per month.

**User Interface**:
- Budget page with month selector
- Per-category budget input
- Create/edit/delete budgets
- Budget list for selected month

**Business Rules**:
- Budget is per category per month (YYYY-MM format)
- Budget amount must be positive
- One budget per category per month
- Budgets reference categories by ID (not free text)

**API Endpoints**:

```
GET    /budgets              → Budget[]
       ?month=YYYY-MM
GET    /budgets/{id}         → Budget
POST   /budgets              → Budget
PUT    /budgets/{id}         → Budget
DELETE /budgets/{id}         → { "message" }
```

---

## Phase 2 Features (Planned)

### F2.1: Budget Progress & Alerts

**Description**: Visual progress indicators and alerts when approaching budget limits.

**User Interface**:
- Progress bars per budgeted category
- Color coding: green (<70%), yellow (70-90%), red (>90%)
- Percentage and remaining amount display
- Alert banners on dashboard
- Alert thresholds: 80% (warning), 90% (critical), 100% (exceeded)
- Dismissible alerts

**Business Rules**:
- Progress = (Spent in category for month / Budgeted amount) * 100
- Spent calculated from expense transactions matching category and month
- Alerts generated when threshold crossed (one per threshold per month)
- Alerts are in-app only (no email)

**API Endpoints**:

```
GET /budgets/progress?month=2025-01    → BudgetProgress[]
GET /alerts?month=2025-01              → Alert[]
PUT /alerts/{id}/dismiss               → Alert
```

```json
// GET /budgets/progress
{
  "budgets": [
    {
      "category_id": 3,
      "category_name": "Groceries",
      "budgeted": 400.00,
      "spent": 280.00,
      "remaining": 120.00,
      "percentage": 70.0,
      "status": "on_track"
    }
  ],
  "month": "2025-01",
  "total_budgeted": 2000.00,
  "total_spent": 1400.00
}
```

---

### F2.2: Recurring Transactions

**Description**: Automatically create transactions on a schedule for regular income/expenses.

**User Interface**:
- Recurring transaction setup form
- Fields: amount, description, type, category, account, frequency, start date, end date
- Frequency: daily, weekly, monthly, yearly
- For monthly: day of month selector
- For weekly: day of week selector
- Active/inactive toggle
- Upcoming schedule view
- Skip next / pause / resume controls

**Business Rules**:
- Transactions created via lazy evaluation (checked on dashboard/transaction page load)
- On check: if `next_date <= today` and `is_active`, create transaction and advance `next_date`
- `last_executed_date` prevents double-creation after app restarts
- End date is optional (runs indefinitely if not set)
- Paused recurring transactions (`is_active = false`) are skipped
- Created transactions are normal transactions (editable/deletable independently)

**API Endpoints**:

```
GET    /recurring                   → RecurringTransaction[]
GET    /recurring/{id}              → RecurringTransaction
POST   /recurring                   → RecurringTransaction
PUT    /recurring/{id}              → RecurringTransaction
DELETE /recurring/{id}              → { "message" }
POST   /recurring/{id}/skip-next   → RecurringTransaction
POST   /recurring/{id}/pause       → RecurringTransaction
POST   /recurring/{id}/resume      → RecurringTransaction
POST   /recurring/process           → { "created": int }  # trigger lazy processing
```

---

### F2.3: Savings Goals

**Description**: Create and track progress toward specific financial targets.

**User Interface**:
- Goal cards with progress visualization (progress bar or ring)
- Create goal: name, target amount, target date (optional), category
- Contribute to goal (add amount)
- Contribution history
- Projected completion date based on average contribution rate
- Goal categories: emergency_fund, vacation, major_purchase, investment, custom

**Business Rules**:
- Goals have target amount and optional deadline
- Progress = current_amount / target_amount * 100
- Contributions are separate records (with dates)
- Projection = target_date estimated from average monthly contribution rate
- Goals can be marked complete (archived)
- No direct link to transactions (contributions are standalone)

**API Endpoints**:

```
GET    /goals                       → Goal[]
GET    /goals/{id}                  → Goal (with contributions)
POST   /goals                       → Goal
PUT    /goals/{id}                  → Goal
DELETE /goals/{id}                  → { "message" }
POST   /goals/{id}/contribute       → Contribution
GET    /goals/{id}/projection       → { "estimated_date", "monthly_rate" }
```

---

### F2.4: Transaction Search & Pagination

**Description**: Search transactions by description and paginate large result sets.

**User Interface**:
- Search input on transactions page
- Results update as user types (debounced)
- Pagination controls (page number, page size)
- Result count display

**Business Rules**:
- Search matches against description (case-insensitive LIKE)
- Pagination defaults: page 1, 50 per page
- Search combines with existing filters (date, category, account)
- Total count returned for pagination UI

**API Enhancement**:

```
GET /transactions?search=grocery&page=1&page_size=50

// Response adds pagination metadata
{
  "items": [...],
  "total": 234,
  "page": 1,
  "page_size": 50,
  "pages": 5
}
```

---

## Phase 3 Features (Planned)

### F3.1: SimpleFIN Bank Sync

**Description**: Connect bank accounts via SimpleFIN for automatic transaction import.

**User Interface**:
- Settings page > Bank Connections section
- "Connect Bank" button → instructions + Setup Token input
- Connected accounts list with sync status
- Manual "Sync Now" button per connection
- Sync history log (date, imported count, skipped count, status)
- Disconnect button with confirmation

**SimpleFIN Flow**:
1. User visits https://beta-bridge.simplefin.org and gets Setup Token
2. User pastes Setup Token into the app
3. App exchanges Setup Token → Access Token (one-time API call)
4. Access Token encrypted and stored in `bank_connections` table
5. On sync: app uses Access Token to pull up to 90 days of transactions
6. Transactions deduplicated and imported

**Business Rules**:
- Setup Token can only be used once (exchange for Access Token)
- Access Token encrypted at rest (Fernet, key from env var)
- Max 24 API requests per day per connection (SimpleFIN rate limit)
- Deduplication: match on date + absolute amount + normalized description
- Synced transactions get `source = "simplefin"` metadata
- User can map SimpleFIN accounts to existing app accounts
- User can revoke access from SimpleFIN dashboard at any time

**API Endpoints**:

```
GET    /bank-connections                    → BankConnection[]
POST   /bank-connections                    → BankConnection
       { "setup_token": "...", "account_id": 1 }
DELETE /bank-connections/{id}               → { "message" }
POST   /bank-connections/{id}/sync          → SyncResult
GET    /bank-connections/{id}/sync-history   → SyncLog[]
```

```json
// POST /bank-connections/{id}/sync response
{
  "synced_at": "2025-03-15T10:00:00Z",
  "transactions_imported": 12,
  "transactions_skipped": 3,
  "status": "success"
}
```

**Security Requirements**:
- Access tokens encrypted with Fernet (symmetric encryption)
- Encryption key: `BANK_SYNC_ENCRYPTION_KEY` environment variable
- Never log or expose access tokens in API responses
- Token stored only in `bank_connections.access_token_encrypted`

---

### F3.2: OFX/QFX File Import

**Description**: Import bank statement files in OFX/QFX format (common bank export format).

**User Interface**:
- Import button on transactions page → file type selector (CSV, OFX, QFX)
- Account selector
- Preview of parsed transactions before import
- Import results summary

**Business Rules**:
- Supports OFX 1.x (SGML) and OFX 2.x (XML)
- QFX is Quicken's OFX variant (same parser)
- Same deduplication logic as bank sync
- Account ID required for import target

**API Endpoint**: `POST /import/ofx` (multipart/form-data)

---

## Phase 4 Features (Planned)

### F4.1: Spending Trends

**Description**: Visualize how spending patterns change over time.

**User Interface**:
- Line chart showing spending over time
- Category filter (single or multi-select)
- Time range selector (3m, 6m, 1y, all)
- Trend indicators (up/down arrows with percentage)

**API Endpoint**: `GET /analytics/trends?period=6m&category_id=all`

---

### F4.2: Cash Flow Forecast

**Description**: Predict future balance based on recurring transactions and historical patterns.

**User Interface**:
- Forecast chart (30/60/90 days)
- Upcoming known transactions (recurring)
- Projected balance line with confidence band
- Warning markers for projected low balance

**Business Rules**:
- Known future: recurring transactions scheduled dates
- Unknown future: average daily spending from last 3 months
- Confidence decreases over time (95% at 7 days, 70% at 90 days)
- Alert if projected balance drops below user-defined threshold

**API Endpoint**: `GET /analytics/forecast?days=30`

---

### F4.3: Report Export

**Description**: Generate downloadable reports in PDF and CSV format.

**User Interface**:
- Report page with date range and category filters
- Preview of report contents
- Download buttons for PDF and CSV
- Report types: monthly summary, category breakdown, full transaction list

**API Endpoints**:
```
GET /reports/monthly?month=2025-01&format=pdf   → file download
GET /reports/monthly?month=2025-01&format=csv   → file download
GET /reports/transactions?start_date=...&format=csv → file download
```

---

## Non-Functional Requirements

### Performance
- API response time: < 200ms for all endpoints
- Page load time: < 2 seconds
- Support up to 50,000 transactions per database
- Bank sync completion: < 30 seconds

### Security
- Input validation on all endpoints (Pydantic)
- SQL injection prevention via SQLAlchemy ORM
- XSS prevention via React
- CORS configured for deployment context
- Bank sync tokens encrypted at rest

### Usability
- Mobile-responsive design (Tailwind breakpoints)
- Keyboard navigation support
- Clear error messages on all forms
- Loading states for async operations

### Accessibility
- WCAG 2.1 AA compliance target
- Screen reader compatible form labels
- Color contrast ratios met
- Focus indicators visible

---

**Last Updated**: 2026-02-09
**Document Version**: 2.0
