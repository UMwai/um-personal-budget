## 2024-05-22 - [Backend Aggregation Bottleneck]
**Learning:** Fetching full ORM objects (e.g., 10k Transactions) just to calculate a sum in Python is a major bottleneck (0.26s vs 0.02s).
**Action:** Always prefer SQL-side aggregation (`func.sum`, `case`) over Python-side iteration for dashboard statistics.
