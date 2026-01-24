## 2024-05-23 - [N+1 in Dashboard Stats]
**Learning:** The dashboard endpoint was fetching all transactions into Python memory to calculate total income and expenses. This is an O(N) operation in application memory and scales poorly with the number of transactions. SQL aggregation is much more efficient as it pushes the computation to the database.
**Action:** Always prefer `func.sum` and `group_by` in SQL over iterating through ORM objects in Python for simple aggregations.
