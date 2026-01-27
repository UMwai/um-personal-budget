## 2024-05-23 - Python-side Aggregation Anti-pattern
**Learning:** The dashboard endpoint was fetching all transaction records into memory to calculate simple sums (income/expense), causing linear performance degradation with dataset size.
**Action:** Always prefer SQL-side aggregation (e.g., `func.sum` with `case`) over fetching records into Python for statistical summaries.
