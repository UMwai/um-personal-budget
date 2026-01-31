## 2024-05-22 - [SQLAlchemy Filter Anti-Pattern]
**Learning:** Passing `True` (Python boolean) to `sqlalchemy.Query.filter()` (e.g., `filter(condition if check else True)`) is invalid and causes runtime errors.
**Action:** Always use conditional query construction (e.g., `if check: query = query.filter(condition)`) for optional filters.

## 2024-05-22 - [Python vs SQL Aggregation]
**Learning:** Fetching all records (`query.all()`) to sum them in Python is O(N) memory and time, which scales poorly.
**Action:** Use `db.query(func.sum(...))` to push aggregation to the database (O(1) data transfer).
