## 2024-05-23 - [SQL Aggregation vs Python Sum]
**Learning:** Fetching all rows to sum a column in Python is drastically slower than using `func.sum()` in SQL, even for moderate datasets (5000 rows).
**Action:** Always prefer SQL-side aggregation (`func.sum`, `func.count`) over Python-side iteration for statistical data. Use `case` for conditional sums.
