# Project rules

- Amounts are integers in cents. Never use floating point for money.
- `domain` never imports from `data` nor from `sqlite3`.
- SQL always uses bound parameters and always filters by owner.
- Every new business rule comes with a unit test.
