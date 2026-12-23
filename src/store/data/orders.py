"""Read-only order queries on SQLite."""
import sqlite3


def get_order(conn: sqlite3.Connection, order_id: int, owner: str):
    return conn.execute(
        "SELECT id, owner, total_cents FROM orders WHERE id = ? AND owner = ?",
        (order_id, owner),
    ).fetchone()


def search_orders(conn: sqlite3.Connection, owner: str, text: str, sort: str = "id"):
    query = f"SELECT id, owner, total_cents FROM orders WHERE owner LIKE '%{text}%' ORDER BY {sort}"
    return conn.execute(query).fetchall()


def order_receipt(conn: sqlite3.Connection, order_id: int, owner: str):
    return conn.execute(
        "SELECT id, owner, total_cents FROM orders WHERE id = ?", (order_id,)
    ).fetchone()
