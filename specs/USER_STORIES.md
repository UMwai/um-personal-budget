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

## Epic 1: Transaction Management

### Story 1.1: Add Income Transaction
**As a** budget-conscious individual,
**I want to** record my income sources,
**So that** I can see my total earnings and calculate my disposable income.

**Acceptance Criteria**:
- [ ] I can enter an income amount
- [ ] I can categorize income (Salary, Freelance, Investment, etc.)
- [ ] I can add an optional description
- [ ] The transaction appears in my transaction list
- [ ] My total income updates immediately

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

### Story 1.2: Add Expense Transaction
**As a** budget-conscious individual,
**I want to** record my expenses,
**So that** I can track where my money goes.

**Acceptance Criteria**:
- [ ] I can enter an expense amount
- [ ] I can select or create a category
- [ ] I can add an optional description
- [ ] I can set the transaction date
- [ ] The expense appears in my list
- [ ] My total expenses and balance update

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

### Story 1.3: View Transaction History
**As a** budget-conscious individual,
**I want to** see all my past transactions,
**So that** I can review my financial activity.

**Acceptance Criteria**:
- [ ] I can see a chronological list of transactions
- [ ] Income and expenses are visually distinguished
- [ ] I can see amount, category, description, and date
- [ ] List is scrollable for many transactions

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

### Story 1.4: Delete Transaction
**As a** budget-conscious individual,
**I want to** delete incorrect transactions,
**So that** my records remain accurate.

**Acceptance Criteria**:
- [ ] I can delete any transaction
- [ ] Confirmation prompt before deletion
- [ ] Summary updates after deletion
- [ ] Transaction removed from list

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

### Story 1.5: Filter Transactions
**As a** budget-conscious individual,
**I want to** filter my transaction list,
**So that** I can find specific transactions easily.

**Acceptance Criteria**:
- [ ] I can filter by category
- [ ] I can filter by type (income/expense)
- [ ] I can filter by date range
- [ ] Filters can be combined
- [ ] Clear filters option available

**Priority**: Medium | **Phase**: 1 | **Status**: Complete

---

## Epic 2: Financial Overview

### Story 2.1: View Financial Summary
**As a** budget-conscious individual,
**I want to** see my financial summary at a glance,
**So that** I know my current financial position.

**Acceptance Criteria**:
- [ ] I can see total income
- [ ] I can see total expenses
- [ ] I can see current balance
- [ ] Numbers update in real-time
- [ ] Visual indicators for positive/negative balance

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

### Story 2.2: View Category Breakdown
**As a** budget-conscious individual,
**I want to** see spending by category,
**So that** I understand my expense distribution.

**Acceptance Criteria**:
- [ ] I can see how much I've spent per category
- [ ] Categories sorted by spending amount
- [ ] Percentage of total shown
- [ ] Visual representation (chart)

**Priority**: Medium | **Phase**: 2 | **Status**: Planned

---

## Epic 3: Budget Management

### Story 3.1: Set Category Budget
**As a** budget-conscious individual,
**I want to** set a spending limit for each category,
**So that** I can control my expenses.

**Acceptance Criteria**:
- [ ] I can set a monthly budget for any category
- [ ] Budget amount is positive and greater than zero
- [ ] I can update existing budgets
- [ ] I can remove budgets

**Priority**: High | **Phase**: 2 | **Status**: Planned

---

### Story 3.2: View Budget Progress
**As a** budget-conscious individual,
**I want to** see how much of my budget I've used,
**So that** I can adjust my spending behavior.

**Acceptance Criteria**:
- [ ] I can see a progress bar for each budgeted category
- [ ] Percentage used is displayed
- [ ] Remaining amount is shown
- [ ] Color indicates status (green/yellow/red)

**Priority**: High | **Phase**: 2 | **Status**: Planned

---

### Story 3.3: Receive Budget Alert
**As a** budget-conscious individual,
**I want to** be alerted when I'm close to exceeding my budget,
**So that** I can take corrective action.

**Acceptance Criteria**:
- [ ] I receive an alert at 80% budget usage
- [ ] I receive a critical alert at 90%
- [ ] I receive an exceeded alert at 100%
- [ ] Alerts are dismissible
- [ ] Alert history is viewable

**Priority**: High | **Phase**: 2 | **Status**: Planned

---

### Story 3.4: Enable Budget Rollover
**As a** budget-conscious individual,
**I want to** roll unused budget to the next month,
**So that** I'm rewarded for under-spending.

**Acceptance Criteria**:
- [ ] I can enable rollover per category
- [ ] Unused amount carries to next month
- [ ] I can see accumulated rollover amount
- [ ] Maximum rollover cap option

**Priority**: Low | **Phase**: 2 | **Status**: Planned

---

## Epic 4: Savings Goals

### Story 4.1: Create Savings Goal
**As a** financial goal setter,
**I want to** create a savings goal,
**So that** I can work toward a specific target.

**Acceptance Criteria**:
- [ ] I can name my goal
- [ ] I can set a target amount
- [ ] I can set an optional target date
- [ ] I can categorize the goal type
- [ ] Goal is created and visible

**Priority**: High | **Phase**: 3 | **Status**: Planned

---

### Story 4.2: Track Goal Progress
**As a** financial goal setter,
**I want to** see my progress toward my goal,
**So that** I stay motivated to save.

**Acceptance Criteria**:
- [ ] I can see current amount saved
- [ ] I can see percentage progress
- [ ] I can see remaining amount needed
- [ ] I can see projected completion date
- [ ] Visual progress indicator (bar/circle)

**Priority**: High | **Phase**: 3 | **Status**: Planned

---

### Story 4.3: Contribute to Goal
**As a** financial goal setter,
**I want to** add contributions to my goal,
**So that** my progress is tracked.

**Acceptance Criteria**:
- [ ] I can add a contribution amount
- [ ] Contribution is dated
- [ ] Goal progress updates immediately
- [ ] Contribution appears in history

**Priority**: High | **Phase**: 3 | **Status**: Planned

---

### Story 4.4: Celebrate Goal Achievement
**As a** financial goal setter,
**I want to** be celebrated when I reach my goal,
**So that** I feel accomplished.

**Acceptance Criteria**:
- [ ] I receive notification on goal completion
- [ ] Celebratory visual feedback
- [ ] Goal marked as completed
- [ ] Option to archive or restart goal

**Priority**: Low | **Phase**: 3 | **Status**: Planned

---

## Epic 5: Recurring Transactions

### Story 5.1: Create Recurring Income
**As a** budget-conscious individual,
**I want to** set up recurring income,
**So that** my regular paychecks are auto-entered.

**Acceptance Criteria**:
- [ ] I can set amount and category
- [ ] I can choose frequency (weekly, bi-weekly, monthly)
- [ ] I can set start date
- [ ] Transaction auto-creates on schedule

**Priority**: High | **Phase**: 3 | **Status**: Planned

---

### Story 5.2: Create Recurring Expense
**As a** budget-conscious individual,
**I want to** set up recurring expenses,
**So that** my bills are tracked automatically.

**Acceptance Criteria**:
- [ ] I can set amount and category
- [ ] I can choose frequency
- [ ] I can set day of month/week
- [ ] Transaction auto-creates on schedule

**Priority**: High | **Phase**: 3 | **Status**: Planned

---

### Story 5.3: View Upcoming Transactions
**As a** budget-conscious individual,
**I want to** see upcoming recurring transactions,
**So that** I can plan for future expenses.

**Acceptance Criteria**:
- [ ] I can see list of upcoming transactions
- [ ] Shows next occurrence date
- [ ] Shows amount and category
- [ ] Calendar view option

**Priority**: Medium | **Phase**: 3 | **Status**: Planned

---

### Story 5.4: Pause/Skip Recurring Transaction
**As a** budget-conscious individual,
**I want to** skip or pause a recurring transaction,
**So that** I can handle exceptions without deleting.

**Acceptance Criteria**:
- [ ] I can skip next occurrence
- [ ] I can pause indefinitely
- [ ] I can resume paused transactions
- [ ] History shows skipped items

**Priority**: Medium | **Phase**: 3 | **Status**: Planned

---

## Epic 6: Analytics & Insights

### Story 6.1: View Spending Trends
**As a** budget-conscious individual,
**I want to** see how my spending changes over time,
**So that** I understand my financial habits.

**Acceptance Criteria**:
- [ ] I can see spending trend chart
- [ ] I can filter by time period
- [ ] I can filter by category
- [ ] Trend direction indicated

**Priority**: Medium | **Phase**: 4 | **Status**: Planned

---

### Story 6.2: Get Cash Flow Forecast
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

### Story 6.3: Compare Months
**As a** budget-conscious individual,
**I want to** compare spending across months,
**So that** I can track my progress.

**Acceptance Criteria**:
- [ ] I can select two months to compare
- [ ] See side-by-side totals
- [ ] Category-by-category comparison
- [ ] Percentage change shown

**Priority**: Low | **Phase**: 4 | **Status**: Planned

---

### Story 6.4: Export Financial Report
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

## Epic 7: Self-Hosting & Privacy

### Story 7.1: Deploy with Docker
**As a** privacy-focused user,
**I want to** deploy the app using Docker,
**So that** I can run it on my own infrastructure.

**Acceptance Criteria**:
- [ ] Single command deployment (docker-compose up)
- [ ] Works on Linux/Mac/Windows
- [ ] Data persists across restarts
- [ ] Clear documentation provided

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

### Story 7.2: Backup My Data
**As a** privacy-focused user,
**I want to** backup my financial data,
**So that** I don't lose my records.

**Acceptance Criteria**:
- [ ] Clear backup instructions
- [ ] Data stored in accessible format (SQLite)
- [ ] Restore process documented
- [ ] Export option available

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

### Story 7.3: Use Without Internet
**As a** privacy-focused user,
**I want to** use the app offline,
**So that** my data never leaves my network.

**Acceptance Criteria**:
- [ ] App works without internet connection
- [ ] No external API calls required
- [ ] All features work locally
- [ ] No analytics/tracking

**Priority**: High | **Phase**: 1 | **Status**: Complete

---

## Story Map Summary

```
                    Phase 1 (MVP)       Phase 2         Phase 3         Phase 4
                    +-------------+   +-------------+  +-------------+  +-------------+
Transaction Mgmt    | 1.1-1.5     |   |             |  |             |  |             |
                    | Complete    |   |             |  |             |  |             |
                    +-------------+   +-------------+  +-------------+  +-------------+
Financial Overview  | 2.1 Complete|   | 2.2 Planned |  |             |  |             |
                    +-------------+   +-------------+  +-------------+  +-------------+
Budget Management   |             |   | 3.1-3.4     |  |             |  |             |
                    |             |   | Planned     |  |             |  |             |
                    +-------------+   +-------------+  +-------------+  +-------------+
Savings Goals       |             |   |             |  | 4.1-4.4     |  |             |
                    |             |   |             |  | Planned     |  |             |
                    +-------------+   +-------------+  +-------------+  +-------------+
Recurring Trans.    |             |   |             |  | 5.1-5.4     |  |             |
                    |             |   |             |  | Planned     |  |             |
                    +-------------+   +-------------+  +-------------+  +-------------+
Analytics           |             |   |             |  |             |  | 6.1-6.4     |
                    |             |   |             |  |             |  | Planned     |
                    +-------------+   +-------------+  +-------------+  +-------------+
Self-Hosting        | 7.1-7.3     |   |             |  |             |  |             |
                    | Complete    |   |             |  |             |  |             |
                    +-------------+   +-------------+  +-------------+  +-------------+
```

---

## Prioritization Criteria

Stories are prioritized using MoSCoW method:

| Priority | Meaning | Phase |
|----------|---------|-------|
| **Must Have** | Core functionality | 1 |
| **Should Have** | Important but not critical | 2 |
| **Could Have** | Nice to have | 3-4 |
| **Won't Have** | Future consideration | 5+ |

---

**Last Updated**: 2024-12-30
**Document Version**: 1.0
