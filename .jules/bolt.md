## 2024-05-22 - Missing Eager Loading for Transactions
**Learning:** `get_transactions` endpoint was fetching `Transaction` objects which had lazy-loaded relationships (`account`, `category`). This would cause N+1 queries if serialized with those fields, or prevent the frontend from displaying names if those fields were omitted.
**Action:** Use `joinedload` in SQLAlchemy queries to eagerly load related entities when they are needed for the response schema.
