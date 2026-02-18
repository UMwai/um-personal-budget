# Personal Budget Tracker - User Stories

## Overview

User stories organized by persona and feature area. Each story follows the format:
**As a [persona], I want [capability] so that [benefit].**

---

## Personas

### Primary: Budget-Conscious Individual
- **Name**: Alex
- **Age**: 30
- **Profile**: Works full-time, wants to save more money, frustrated with subscription-based budget apps
- **Goals**: Track spending, set budgets, save for goals
- **Pain Points**: Privacy concerns, complexity of existing tools, subscription fatigue

### Secondary: Privacy-Focused User
- **Name**: Sam
- **Age**: 35
- **Profile**: Technical professional, prefers self-hosted solutions
- **Goals**: Full control over financial data, simple deployment
- **Pain Points**: Data harvesting by commercial apps, cloud dependencies

### Secondary: Financial Goal Setter
- **Name**: Jordan
- **Age**: 28
- **Profile**: Young professional saving for major life events
- **Goals**: Emergency fund, vacation savings, future home down payment
- **Pain Points**: Difficulty visualizing progress, staying motivated

---

## Epic 1: Account Management

### Story 1.1: Create Financial Account
**As a** budget-conscious individual,
**I want to** create accounts for my bank accounts, credit cards, and investment accounts,
**So that** I can track balances across all my finances.

**Acceptance Criteria**:
- [x] I can create an account with a name
- [x] I can set the account type (checking, savings, credit, investment)
- [x] I can set an initial balance
- [x] The account appears in my accounts list

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

### Story 1.2: Manage Accounts
**As a** budget-conscious individual,
**I want to** edit and delete my accounts,
**So that** I can keep my account list accurate.

**Acceptance Criteria**:
- [x] I can edit account name, type, and balance
- [x] I can delete an account
- [x] Account list updates immediately

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

## Epic 2: Transaction Management

### Story 2.1: Add Income Transaction
**As a** budget-conscious individual,
**I want to** record my income sources,
**So that** I can see my total earnings and calculate my disposable income.

**Acceptance Criteria**:
- [x] I can enter an income amount
- [x] I can select an account for the income
- [x] I can categorize income (via category dropdown)
- [x] I can add a description
- [x] I can set the transaction date
- [x] The transaction appears in my transaction list
- [x] My account balance updates immediately

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

### Story 2.2: Add Expense Transaction
**As a** budget-conscious individual,
**I want to** record my expenses,
**So that** I can track where my money goes.

**Acceptance Criteria**:
- [x] I can enter an expense amount
- [x] I can select an account
- [x] I can select or create a category
- [x] I can add a description
- [x] I can set the transaction date
- [x] The expense appears in my list
- [x] My account balance decreases by the amount

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

### Story 2.3: Edit Transaction
**As a** budget-conscious individual,
**I want to** edit existing transactions,
**So that** I can fix mistakes without deleting and re-entering.

**Acceptance Criteria**:
- [x] I can edit any field of an existing transaction
- [x] Account balance correctly adjusts (reverts old, applies new)
- [x] If I change the account, both old and new account balances update
- [x] Updated transaction appears in the list with new values

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

### Story 2.4: Delete Transaction
**As a** budget-conscious individual,
**I want to** delete incorrect transactions,
**So that** my records remain accurate.

**Acceptance Criteria**:
- [x] I can delete any transaction
- [x] Account balance reverts the deleted amount
- [x] Transaction removed from list

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

### Story 2.5: Filter Transactions
**As a** budget-conscious individual,
**I want to** filter my transaction list,
**So that** I can find specific transactions easily.

**Acceptance Criteria**:
- [x] I can filter by date range
- [x] I can filter by category
- [x] I can filter by account
- [ ] Filters can be combined
- [ ] Clear filters option available

**Priority**: Medium | **Phase**: 1 | **Status**: Mostly Complete

---

### Story 2.6: Search Transactions
**As a** budget-conscious individual,
**I want to** search my transactions by description,
**So that** I can quickly find specific entries.

**Acceptance Criteria**:
- [ ] I can type in a search box
- [ ] Results filter as I type (debounced)
- [ ] Search matches against transaction description
- [ ] Search combines with existing filters

**Priority**: Medium | **Phase**: 2 | **Status**: Planned

---

## Epic 3: Financial Overview

### Story 3.1: View Financial Summary
**As a** budget-conscious individual,
**I want to** see my financial summary at a glance,
**So that** I know my current financial position.

**Acceptance Criteria**:
- [x] I can see total income for a period
- [x] I can see total expenses for a period
- [x] I can see net (income - expenses)
- [x] I can see breakdown by category
- [x] I can see account balances
- [x] I can filter by date range

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

## Epic 4: Category Management

### Story 4.1: Manage Categories
**As a** budget-conscious individual,
**I want to** organize my transactions into categories,
**So that** I understand my spending patterns.

**Acceptance Criteria**:
- [x] I can create categories with a name and type (income/expense)
- [x] I can set a parent category (hierarchical)
- [x] I can edit categories
- [x] I can delete categories
- [x] Categories appear in transaction form dropdowns

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

## Epic 5: Budget Management

### Story 5.1: Set Monthly Budget
**As a** budget-conscious individual,
**I want to** set a monthly spending budget for each category,
**So that** I can control my expenses.

**Acceptance Criteria**:
- [x] I can set a budget amount for a category for a specific month
- [x] I can update existing budgets
- [x] I can delete budgets
- [x] I can view budgets filtered by month

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

### Story 5.2: View Budget Progress
**As a** budget-conscious individual,
**I want to** see how much of my budget I've used,
**So that** I can adjust my spending behavior.

**Acceptance Criteria**:
- [ ] I can see a progress bar for each budgeted category
- [ ] Percentage used is displayed
- [ ] Remaining amount is shown
- [ ] Color indicates status (green <70%, yellow 70-90%, red >90%)

**Priority**: High | **Phase**: 2 | **Status**: Planned

---

### Story 5.3: Receive Budget Alert
**As a** budget-conscious individual,
**I want to** be alerted when I'm close to exceeding my budget,
**So that** I can take corrective action.

**Acceptance Criteria**:
- [ ] I receive a warning at 80% budget usage
- [ ] I receive a critical alert at 90%
- [ ] I receive an exceeded alert at 100%
- [ ] Alerts are dismissible
- [ ] Alert history is viewable

**Priority**: High | **Phase**: 2 | **Status**: Planned

---

## Epic 6: Import & Data Entry

### Story 6.1: Import CSV Transactions
**As a** budget-conscious individual,
**I want to** import transactions from a CSV file,
**So that** I can bulk-add historical data.

**Acceptance Criteria**:
- [x] I can upload a .csv file
- [x] I select which account to import into
- [x] Transactions are created from CSV rows
- [x] Categories are auto-created if they don't exist
- [x] I see how many were imported and any errors
- [x] Account balance updates for each imported transaction

**Priority**: Medium | **Phase**: 1 | **Status**: Complete

---

### Story 6.2: Import OFX/QFX Statements
**As a** budget-conscious individual,
**I want to** import bank statement files (OFX/QFX format),
**So that** I can import data directly from my bank's export.

**Acceptance Criteria**:
- [ ] I can upload .ofx or .qfx files
- [ ] I select which account to import into
- [ ] Transactions are parsed from the file
- [ ] Duplicates are detected and skipped
- [ ] I see import results summary

**Priority**: Medium | **Phase**: 3 | **Status**: Planned

---

## Epic 7: Bank Sync

### Story 7.1: Connect Bank Account
**As a** budget-conscious individual,
**I want to** connect my bank account for automatic transaction sync,
**So that** I don't have to manually enter every transaction.

**Acceptance Criteria**:
- [ ] I can navigate to Settings > Bank Connections
- [ ] I see instructions for getting a SimpleFIN Setup Token
- [ ] I can paste my Setup Token
- [ ] I select which app account to sync to
- [ ] The connection is established and confirmed
- [ ] My bank credentials never touch this app

**Priority**: High | **Phase**: 3 | **Status**: Planned

---

### Story 7.2: Sync Transactions from Bank
**As a** budget-conscious individual,
**I want to** pull my latest transactions from my bank,
**So that** my records are always up to date.

**Acceptance Criteria**:
- [ ] I can click "Sync Now" on a bank connection
- [ ] New transactions are imported into my account
- [ ] Duplicate transactions are not re-imported
- [ ] I see how many were imported and skipped
- [ ] Account balance updates with new transactions
- [ ] Sync completes within 30 seconds

**Priority**: High | **Phase**: 3 | **Status**: Planned

---

### Story 7.3: View Sync History
**As a** budget-conscious individual,
**I want to** see when my bank last synced and what was imported,
**So that** I can verify my data is current.

**Acceptance Criteria**:
- [ ] I can see last sync date per connection
- [ ] I can see sync history (date, imported count, skipped count, status)
- [ ] Failed syncs show error details
- [ ] I can identify transactions that came from sync

**Priority**: Medium | **Phase**: 3 | **Status**: Planned

---

### Story 7.4: Disconnect Bank Account
**As a** privacy-focused user,
**I want to** disconnect my bank at any time,
**So that** I maintain control over my data access.

**Acceptance Criteria**:
- [ ] I can disconnect a bank connection from settings
- [ ] Confirmation prompt before disconnecting
- [ ] Previously synced transactions remain (not deleted)
- [ ] Access token is deleted from the database
- [ ] I'm reminded I can also revoke from SimpleFIN's dashboard

**Priority**: High | **Phase**: 3 | **Status**: Planned

---

## Epic 8: Recurring Transactions

### Story 8.1: Create Recurring Transaction
**As a** budget-conscious individual,
**I want to** set up recurring transactions,
**So that** my regular bills and income are tracked automatically.

**Acceptance Criteria**:
- [ ] I can set amount, description, type, category, and account
- [ ] I can choose frequency (daily, weekly, monthly, yearly)
- [ ] I can set day of month (for monthly) or day of week (for weekly)
- [ ] I can set a start date
- [ ] I can set an optional end date
- [ ] Transaction auto-creates on schedule

**Priority**: High | **Phase**: 2 | **Status**: Planned

---

### Story 8.2: Manage Recurring Transactions
**As a** budget-conscious individual,
**I want to** pause, skip, or delete recurring transactions,
**So that** I can handle exceptions without losing the schedule.

**Acceptance Criteria**:
- [ ] I can pause a recurring transaction (stops creating)
- [ ] I can resume a paused recurring transaction
- [ ] I can skip the next occurrence only
- [ ] I can edit the recurring transaction details
- [ ] I can delete the recurring transaction entirely
- [ ] Pausing/skipping doesn't affect already-created transactions

**Priority**: Medium | **Phase**: 2 | **Status**: Planned

---

### Story 8.3: View Upcoming Transactions
**As a** budget-conscious individual,
**I want to** see upcoming recurring transactions,
**So that** I can plan for future expenses.

**Acceptance Criteria**:
- [ ] I can see list of upcoming scheduled transactions
- [ ] Shows next occurrence date, amount, and category
- [ ] Paused items are visually distinct
- [ ] I can see the full schedule for each recurring item

**Priority**: Medium | **Phase**: 2 | **Status**: Planned

---

## Epic 9: Savings Goals

### Story 9.1: Create Savings Goal
**As a** financial goal setter,
**I want to** create a savings goal,
**So that** I can work toward a specific target.

**Acceptance Criteria**:
- [ ] I can name my goal
- [ ] I can set a target amount
- [ ] I can set an optional target date
- [ ] I can categorize the goal (emergency fund, vacation, etc.)
- [ ] Goal is created and visible on goals page

**Priority**: High | **Phase**: 2 | **Status**: Planned

---

### Story 9.2: Track Goal Progress
**As a** financial goal setter,
**I want to** see my progress toward my goal,
**So that** I stay motivated to save.

**Acceptance Criteria**:
- [ ] I can see current amount saved
- [ ] I can see percentage progress (visual bar/ring)
- [ ] I can see remaining amount needed
- [ ] I can see projected completion date
- [ ] Color coding based on on-track/behind status

**Priority**: High | **Phase**: 2 | **Status**: Planned

---

### Story 9.3: Contribute to Goal
**As a** financial goal setter,
**I want to** add contributions to my goal,
**So that** my progress is tracked.

**Acceptance Criteria**:
- [ ] I can add a contribution amount with date
- [ ] Goal progress updates immediately
- [ ] Contribution appears in goal history
- [ ] I can see all past contributions

**Priority**: High | **Phase**: 2 | **Status**: Planned

---

## Epic 10: Analytics & Insights

### Story 10.1: View Spending Trends
**As a** budget-conscious individual,
**I want to** see how my spending changes over time,
**So that** I understand my financial habits.

**Acceptance Criteria**:
- [ ] I can see spending trend chart
- [ ] I can filter by time period (3m, 6m, 1y, all)
- [ ] I can filter by category
- [ ] Trend direction indicated (up/down arrows)

**Priority**: Medium | **Phase**: 4 | **Status**: Planned

---

### Story 10.2: Get Cash Flow Forecast
**As a** budget-conscious individual,
**I want to** see my projected future balance,
**So that** I can plan ahead.

**Acceptance Criteria**:
- [ ] I can see 30/60/90 day forecast
- [ ] Recurring transactions factored in
- [ ] Warning for projected negative balance
- [ ] Confidence level shown

**Priority**: Medium | **Phase**: 4 | **Status**: Planned

---

### Story 10.3: Export Financial Report
**As a** budget-conscious individual,
**I want to** export my financial data,
**So that** I have records for taxes or other purposes.

**Acceptance Criteria**:
- [ ] I can export as CSV
- [ ] I can export as PDF report
- [ ] Date range selection
- [ ] Category filtering option

**Priority**: Medium | **Phase**: 4 | **Status**: Planned

---

## Epic 11: Self-Hosting & Privacy

### Story 11.1: Deploy with Docker
**As a** privacy-focused user,
**I want to** deploy the app using Docker,
**So that** I can run it on my own infrastructure.

**Acceptance Criteria**:
- [x] Single command deployment (docker-compose up)
- [x] Works on Linux/Mac/Windows
- [x] Data persists across restarts
- [x] Health checks on both containers

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

### Story 11.2: Use Without Internet
**As a** privacy-focused user,
**I want to** use the app offline,
**So that** my data never leaves my network.

**Acceptance Criteria**:
- [x] App works without internet connection
- [x] No external API calls required (except optional bank sync)
- [x] All core features work locally
- [x] No analytics or tracking

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

### Story 11.3: Control Bank Data Access
**As a** privacy-focused user,
**I want to** control exactly what bank data the app can access,
**So that** I maintain privacy even with bank sync enabled.

**Acceptance Criteria**:
- [ ] Bank sync is fully optional (app works without it)
- [ ] App never sees my bank credentials
- [ ] I can revoke bank access at any time
- [ ] I can see exactly what data was synced
- [ ] Access tokens are encrypted at rest

**Priority**: High | **Phase**: 3 | **Status**: Planned

---

## Story Map Summary

```
                    Phase 1 (Done)      Phase 2 (Next)    Phase 3           Phase 4
                    +-------------+   +-------------+   +-------------+   +-------------+
Account Mgmt        | 1.1-1.2     |   |             |   |             |   |             |
                    | Complete    |   |             |   |             |   |             |
                    +-------------+   +-------------+   +-------------+   +-------------+
Transaction Mgmt    | 2.1-2.5     |   | 2.6 Search  |   |             |   |             |
                    | Complete    |   | Planned     |   |             |   |             |
                    +-------------+   +-------------+   +-------------+   +-------------+
Financial Overview  | 3.1 Complete|   |             |   |             |   |             |
                    +-------------+   +-------------+   +-------------+   +-------------+
Category Mgmt       | 4.1 Complete|   |             |   |             |   |             |
                    +-------------+   +-------------+   +-------------+   +-------------+
Budget Management   | 5.1 Complete|   | 5.2-5.3     |   |             |   |             |
                    |             |   | Planned     |   |             |   |             |
                    +-------------+   +-------------+   +-------------+   +-------------+
Import              | 6.1 Complete|   |             |   | 6.2 OFX     |   |             |
                    |             |   |             |   | Planned     |   |             |
                    +-------------+   +-------------+   +-------------+   +-------------+
Bank Sync           |             |   |             |   | 7.1-7.4     |   |             |
                    |             |   |             |   | Planned     |   |             |
                    +-------------+   +-------------+   +-------------+   +-------------+
Recurring Trans.    |             |   | 8.1-8.3     |   |             |   |             |
                    |             |   | Planned     |   |             |   |             |
                    +-------------+   +-------------+   +-------------+   +-------------+
Savings Goals       |             |   | 9.1-9.3     |   |             |   |             |
                    |             |   | Planned     |   |             |   |             |
                    +-------------+   +-------------+   +-------------+   +-------------+
Analytics           |             |   |             |   |             |   | 10.1-10.3   |
                    |             |   |             |   |             |   | Planned     |
                    +-------------+   +-------------+   +-------------+   +-------------+
Self-Hosting        | 11.1-11.2   |   |             |   | 11.3        |   |             |
                    | Complete    |   |             |   | Planned     |   |             |
                    +-------------+   +-------------+   +-------------+   +-------------+
```

---

## Prioritization Criteria

Stories are prioritized using MoSCoW method:

| Priority | Meaning | Phases |
|----------|---------|--------|
| **Must Have** | Core tracking & management | 1 (done) |
| **Should Have** | Budget intelligence, automation, goals | 2 |
| **Could Have** | Bank sync, advanced import | 3 |
| **Want to Have** | Analytics, reporting, forecasting | 4 |

---

**Last Updated**: 2026-02-09
**Document Version**: 2.0
