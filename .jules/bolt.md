## 2024-05-23 - SQL Aggregation vs Python Loop
**Learning:** Fetching all records to calculate sums in Python (`query.all()` + `sum()`) is a significant performance bottleneck (O(n) memory and time), even for moderate datasets (5000 rows).
**Action:** Always prefer SQL-side aggregation (e.g., `func.sum`) which pushes the computation to the database engine and returns only the result (O(1) data transfer). In this case, it yielded a ~6x speedup.
