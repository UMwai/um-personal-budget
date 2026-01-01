## 2024-05-24 - SQL Aggregation for Dashboard Stats
**Learning:** Fetching all records into Python memory for simple summation is a major bottleneck. Using SQL `func.sum(case(...))` is orders of magnitude faster (0.47s -> 0.03s for 20k records).
**Action:** Always prefer SQL-side aggregation for dashboard stats and summaries.
