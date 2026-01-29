## 2024-05-22 - SQL Aggregation vs Python Loop
**Learning:** Fetching all records (`query.all()`) to calculate sums in Python causes O(N) memory usage and significantly slower performance (0.15s vs 0.007s for 10k records).
**Action:** Always prefer `db.query(func.sum(case(...)))` for aggregate statistics, especially in dashboard endpoints.
