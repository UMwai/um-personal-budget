# Personal Budget Tracker - Product Roadmap

> **Vision**: A simple, powerful personal finance tool that helps users take control of their money through intuitive tracking, smart budgeting, and automated bank sync — all self-hosted and privacy-first.

## Target User

**Primary Persona**: Budget-conscious individuals (25-45 years old) who want a self-hosted, privacy-first solution for tracking personal finances without subscription fees or data harvesting.

**Pain Points**:
- Privacy concerns with cloud budgeting apps
- Subscription fatigue from paid finance tools
- Overly complex features in existing solutions
- Lack of control over personal financial data
- Manual data entry is tedious without bank sync

## Phase Overview

```
Phase 1 (Complete)    Phase 2 (Next)      Phase 3              Phase 4
+--------------+   +--------------+    +--------------+     +--------------+
| Core         |   | Smart        |    | Bank Sync    |     | Advanced     |
| Foundation   |-->| Budgeting+   |--> | & Automation |---> | Analytics    |
|              |   |              |    |              |     |              |
| - Accounts   |   | - Budget     |    | - SimpleFIN  |     | - Cash flow  |
| - Categories |   |   alerts     |    |   bank sync  |     |   forecast   |
| - Transact.  |   | - Recurring  |    | - Sync mgmt  |     | - Spending   |
| - Budgets    |   |   transact.  |    | - Dedup      |     |   patterns   |
| - CSV import |   | - Savings    |    | - OFX/QFX    |     | - Reports    |
| - Dashboard  |   |   goals      |    |   import     |     |   export     |
+--------------+   +--------------+    +--------------+     +--------------+
```

---

## Phase 1: Core Foundation (Complete)

**Status**: Complete

### Delivered Features
- Multi-account management (checking, savings, credit, investment)
- Hierarchical category system with income/expense types
- Full transaction CRUD with automatic account balance tracking
- Transfer transaction type between accounts
- Monthly budget management per category
- Financial dashboard with category and account breakdowns
- CSV file import with auto-category creation
- Docker-based deployment with health checks
- REST API with full OpenAPI documentation
- Multi-page React frontend with sidebar navigation

### Technical Stack
- **Backend**: FastAPI + SQLAlchemy + Pydantic v2 + SQLite
- **Frontend**: React 19 + Vite + TypeScript + React Router + TanStack React Query + Tailwind CSS + Lucide icons
- **Deployment**: Docker Compose with Nginx, health checks, restart policies

---

## Phase 2: Smart Budgeting & Goals (Next)

**Goal**: Add budget intelligence, recurring transaction automation, and savings goal tracking

### Features

| Feature | Priority | Effort | User Value |
|---------|----------|--------|------------|
| Budget vs. actual progress view | High | Medium | See spending against budget with visual indicators |
| Budget alerts (80/90/100%) | High | Medium | Get warned before overspending |
| Recurring transactions | High | High | Auto-create regular income/expenses on schedule |
| Savings goals | High | Medium | Track progress toward specific financial targets |
| Goal projections | Medium | Medium | See estimated completion date based on savings rate |
| Transaction search | Medium | Low | Full-text search across descriptions |
| Transaction pagination | Medium | Low | Handle large transaction volumes |

### User Stories

1. **As a user**, I want to see how much of my budget I've used per category so I can adjust spending
2. **As a user**, I want alerts when I'm close to exceeding a budget so I don't overspend
3. **As a user**, I want recurring transactions auto-entered so I save time on regular bills/income
4. **As a user**, I want savings goals so I can track progress toward specific targets

### Success Criteria
- [x] Users can set budgets for categories
- [ ] Budget progress bars visible on dashboard and budget page
- [ ] Alert system working for 80%/90%/100% thresholds
- [ ] Recurring transactions support daily/weekly/monthly/yearly
- [ ] Savings goals with contribution tracking and projections
- [ ] Transaction list supports pagination and search

### Technical Requirements
- New database tables: `recurring_transactions`, `goals`, `goal_contributions`
- Scheduler for recurring transaction creation (lazy on-request approach)
- Budget alert calculation service
- Goal projection algorithm
- Alembic migration setup
- Updated dashboard with budget progress components

### Scheduler Design Decision

Since this is a self-hosted app without a background worker, recurring transactions use a **lazy creation** approach:
- On every dashboard load or transaction list load, check `recurring_transactions.next_date <= today`
- Create any overdue transactions, update `next_date` and `last_executed_date`
- This avoids requiring cron jobs or background processes

---

## Phase 3: Bank Sync & Import (Month 3-4)

**Goal**: Eliminate manual data entry by syncing transactions directly from bank accounts

### Bank Sync via SimpleFIN

[SimpleFIN](https://www.simplefin.org/) is the recommended provider because it aligns with the app's privacy-first values:
- **User controls access**: App never sees bank credentials
- **Read-only**: Can only read transactions, not initiate payments
- **Revocable**: User can disable access with one click from SimpleFIN dashboard
- **Affordable**: ~$1.50/month or $15/year
- **Proven**: Used by Actual Budget and other self-hosted finance tools
- **16,000+ institutions**: Powered by MX financial data network

### Features

| Feature | Priority | Effort | User Value |
|---------|----------|--------|------------|
| SimpleFIN bank connection setup | High | High | Link bank accounts for auto-sync |
| Transaction sync (manual trigger) | High | Medium | Pull new transactions on demand |
| Automatic daily sync | Medium | Medium | Keep transactions up to date |
| Duplicate detection | High | Medium | Prevent double-counting synced vs manual entries |
| Sync history & logs | Medium | Low | See when syncs happened and what was imported |
| Connection management | Medium | Low | Add/remove/pause bank connections |
| OFX/QFX file import | Medium | Medium | Import bank statement files directly |
| Account auto-matching | Low | Medium | Map bank accounts to app accounts |

### User Stories

1. **As a user**, I want to connect my bank so transactions sync automatically
2. **As a user**, I want to manually trigger a sync when I want fresh data
3. **As a user**, I want synced transactions to not duplicate my manual entries
4. **As a user**, I want to see a log of what was synced and when
5. **As a user**, I want to disconnect a bank at any time
6. **As a user**, I want to import OFX/QFX files from my bank's website

### Success Criteria
- [ ] SimpleFIN setup token exchange works end-to-end
- [ ] Transactions sync with correct amounts, dates, descriptions
- [ ] Duplicate detection prevents double-counting (by date + amount + normalized description)
- [ ] Sync log shows history with imported/skipped counts
- [ ] User can revoke bank access from within the app
- [ ] Access tokens encrypted at rest in database
- [ ] OFX/QFX import supports major bank export formats

### Technical Requirements
- New tables: `bank_connections`, `sync_log`
- SimpleFIN API client (`httpx` for async HTTP)
- Token encryption (Fernet symmetric encryption, key from env var)
- Transaction deduplication algorithm
- Sync scheduling (same lazy approach as recurring transactions, or optional cron)
- Settings page for managing bank connections
- OFX/QFX parser library

### SimpleFIN Integration Flow

```
Setup (one-time):
1. User gets Setup Token from https://beta-bridge.simplefin.org
2. User pastes token into Settings > Bank Connections
3. Backend POST to SimpleFIN: exchanges Setup Token → Access Token
4. Access Token encrypted and stored in bank_connections

Sync (recurring):
1. Trigger: manual button click or lazy check on dashboard load
2. Backend GET from SimpleFIN API with Access Token
3. Receives up to 90 days of transaction data
4. For each transaction:
   a. Check for duplicates (date + abs(amount) + normalized description)
   b. If new: create Transaction record, update Account balance
   c. If duplicate: skip
5. Log results in sync_log table
6. Return summary to frontend
```

### Security Considerations
- Access tokens must be encrypted at rest (never stored in plaintext)
- Encryption key stored as environment variable, not in code or database
- SimpleFIN rate limit: max 24 requests/day per connection
- No bank credentials ever touch our system (SimpleFIN handles auth)

---

## Phase 4: Advanced Analytics (Month 5-6)

**Goal**: Provide deep insights into spending patterns and financial health

### Features

| Feature | Priority | Effort | User Value |
|---------|----------|--------|------------|
| Spending trends over time | High | Medium | See how spending changes month-over-month |
| Cash flow forecast | High | High | Predict future balance based on patterns |
| Category breakdown charts | Medium | Medium | Pie/bar charts for spending distribution |
| Month-over-month comparison | Medium | Medium | Track progress across months |
| Export reports (PDF/CSV) | Medium | Medium | Records for taxes or personal use |
| Spending pattern detection | Low | High | AI-suggested savings opportunities |

### User Stories

1. **As a user**, I want to see spending trends so I understand my habits
2. **As a user**, I want cash flow forecasting so I can plan ahead
3. **As a user**, I want spending pattern analysis so I can find savings opportunities
4. **As a user**, I want exportable reports for tax prep or personal records

### Success Criteria
- [ ] Trends visualized with interactive charts (Recharts)
- [ ] Cash flow forecast 30/60/90 days out using recurring transactions + historical patterns
- [ ] Reports exportable as PDF and CSV
- [ ] Month comparison with category-level detail

### Technical Requirements
- Analytics service with data aggregation queries
- Recharts integration for interactive charts
- PDF generation (WeasyPrint or reportlab)
- Forecast algorithm incorporating recurring transactions
- Date range selectors and filter components

---

## Future Considerations (Phase 5+)

### Potential Features (Not Committed)
- Multi-currency support
- Family/shared budgets with user authentication
- Investment tracking / net worth dashboard
- Bill reminders and due date notifications
- Mobile app (React Native or PWA)
- Plaid integration (alternative to SimpleFIN for more features)
- GoCardless/Nordigen for EU open banking

### Technical Improvements
- PostgreSQL migration option for multi-user
- User authentication (JWT-based, optional)
- API rate limiting
- Data encryption at rest
- Automated database backups on schedule

---

## Quality Metrics

### Functional Completeness
| Metric | Phase 2 Target | Phase 3 Target | Phase 4 Target |
|--------|----------------|----------------|----------------|
| Acceptance criteria passing | 90%+ | 90%+ | 90%+ |
| API endpoints with tests | 80%+ | 85%+ | 90%+ |
| Frontend pages functional | 100% | 100% | 100% |

### Technical Health
| Metric | Target |
|--------|--------|
| API Response Time | < 200ms |
| Docker Build Time | < 2 min |
| Test Coverage (backend) | > 80% |
| Zero Critical Bugs | Always |
| Database migration success | 100% |

### Reliability
| Metric | Target |
|--------|--------|
| Bank sync success rate | > 95% |
| Data integrity (balance accuracy) | 100% |
| Backup automation | Daily |
| Recovery time | < 5 min |

---

## Release Cadence

- **Minor releases**: Weekly (bug fixes, small improvements)
- **Major releases**: Every 6-8 weeks (new feature phases)
- **Hotfixes**: As needed for critical issues

---

## Dependencies & Risks

### Dependencies
- Python 3.11+ ecosystem stability
- React 19 / TanStack React Query ecosystem
- SQLite performance (acceptable for personal use)
- Docker availability on target platforms
- SimpleFIN Bridge availability and API stability (Phase 3)

### Risks & Mitigations

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| Feature creep | High | Medium | Strict phase scope, user validation |
| Data loss | High | Low | Automated backups, data export, sync log |
| SimpleFIN API changes | Medium | Low | Abstract behind adapter interface |
| SimpleFIN service downtime | Medium | Low | Graceful fallback to manual entry + CSV import |
| Hosting complexity | Medium | Medium | Comprehensive deployment docs |
| Schema migration failures | Medium | Medium | Alembic + backup before migrate |

---

## Next Actions

### Immediate
1. Set up Alembic for database migrations
2. Implement budget progress/alert system
3. Add transaction pagination and search
4. Set up pytest test suite for backend

### Phase 2 Sprint
1. Recurring transactions with lazy scheduler
2. Savings goals with contribution tracking
3. Comprehensive backend test coverage
4. Improve mobile responsiveness

### Phase 3 Preparation
1. Research SimpleFIN API in detail
2. Design token encryption approach
3. Plan deduplication algorithm
4. Create bank sync UI wireframes

---

**Last Updated**: 2026-02-09
**Owner**: Development Team
**Status**: Active Development — Phase 2 Next
