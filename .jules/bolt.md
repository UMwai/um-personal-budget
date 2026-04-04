## 2024-05-22 - Dashboard Optimization
**Learning:** Fetching all records to sum them in Python is O(N) data transfer and memory usage. Using `func.sum` in SQL is O(1) transfer and leverages the DB engine's efficiency.
**Action:** Always prefer SQL aggregation (SUM, AVG, COUNT) for statistics endpoints instead of iterating in Python.
