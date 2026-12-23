"""Read-only order queries on SQLite."""
import sqlite3


def get_order(conn: sqlite3.Connection, order_id: int, owner: str):
    return conn.execute(
        "SELECT id, owner, total_cents FROM orders WHERE id = ? AND owner = ?",
        (order_id, owner),
    ).fetchone()
