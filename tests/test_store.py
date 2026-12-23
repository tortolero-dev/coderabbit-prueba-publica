import sqlite3
import unittest

from store.data import orders
from store.domain import pricing


def sample_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE orders AS "
        "SELECT 1 AS id, 'ana' AS owner, 2550 AS total_cents "
        "UNION ALL SELECT 2, 'luis', 900"
    )
    return conn


class PricingTest(unittest.TestCase):
    def test_promotional_total(self):
        lines = [(100, 2), (50, 1)]
        self.assertEqual(pricing.promotional_total(lines, 20), 200)
        self.assertEqual(pricing.promotional_total(lines, 0), 250)
        self.assertEqual(pricing.promotional_total(lines, 100), 0)

    def test_invalid_promotion(self):
        for percent in (-1, 101):
            with self.assertRaises(ValueError):
                pricing.promotional_total([(100, 1)], percent)


    def test_order_total(self):
        self.assertEqual(pricing.order_total([(1000, 2), (550, 1)]), 2550)

    def test_rejects_zero_quantity(self):
        with self.assertRaises(ValueError):
            pricing.line_total(100, 0)


class OrdersTest(unittest.TestCase):
    def test_owner_only_sees_own_order(self):
        conn = sample_db()
        self.assertEqual(orders.get_order(conn, 1, "ana")[2], 2550)
        self.assertIsNone(orders.get_order(conn, 1, "luis"))


if __name__ == "__main__":
    unittest.main()
