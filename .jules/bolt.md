## 2024-05-24 - N+1 prevention in Pydantic schemas
**Learning:** When adding nested models to Pydantic schemas (e.g. `account` in `Transaction`), Pydantic's `from_attributes=True` will trigger lazy loading for every single row if `joinedload` is not used in the query. This silently creates N+1 performance issues unless strictly paired with eager loading.
**Action:** Always check schema relationships and pair schema updates with query optimizations (`joinedload`). Use `reproduce_n_plus_one` scripts to verify query counts.
