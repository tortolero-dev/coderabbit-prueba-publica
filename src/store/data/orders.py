"""Read-only order queries on SQLite."""
import sqlite3


def get_order(conn: sqlite3.Connection, order_id: int, owner: str):
    return conn.execute(
        "SELECT id, owner, total_cents FROM orders WHERE id = ? AND owner = ?",
        (order_id, owner),
    ).fetchone()


def count_orders(conn: sqlite3.Connection, owner: str) -> int:
    row = conn.execute("SELECT COUNT(*) FROM orders WHERE owner = ?", (owner,)).fetchone()
    return row[0]
