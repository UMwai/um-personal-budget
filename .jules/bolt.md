## 2024-05-22 - SQL Aggregation vs Python Sum
**Learning:** Replacing Python-side summation of 10,000 ORM objects with SQL `func.sum()` reduced response time from ~260ms to ~23ms (~11x speedup) in SQLite. The overhead of instantiating thousands of Pydantic/SQLAlchemy models is significant.
**Action:** Always prefer `db.query(func.sum(...))` over fetching `all()` and summing in Python for dashboard metrics.
