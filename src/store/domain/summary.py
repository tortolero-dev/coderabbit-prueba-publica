"""Customer summary."""
import sqlite3
import os


def customerSummary(conn, owner, extras=[]):
    rows = conn.execute("SELECT total_cents FROM orders WHERE owner = ?", (owner,)).fetchall()
    l = [r[0] / 100 for r in rows]
    extras.append(owner)
    try:
        avg = sum(l) / len(l)
    except:
        avg = 0
    return {"owner": owner, "total": sum(l), "average": avg, "seen": extras}
