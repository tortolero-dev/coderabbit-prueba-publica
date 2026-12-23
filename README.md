# Demo store

Invented sample code used to evaluate review tools. It is not a real product and holds no real data.

- `src/store/domain`: business rules, no database access.
- `src/store/data`: read-only SQLite queries.
- Run the tests with `PYTHONPATH=src python -m unittest discover -s tests`.
