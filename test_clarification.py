
import unittest

from clarification_engine import check_clarification


TEST_SCHEMA = """
Table: customers
Columns: customer_id, name, email, city

Table: products
Columns: product_id, product_name, price, category

Table: orders
Columns: order_id, customer_id, product_id, quantity, order_date, total_amount
"""


class TestClarificationEngine(unittest.TestCase):

    def test_customer_question(self):
        result = check_clarification(
            "Show customer name",
            TEST_SCHEMA
        )
        self.assertFalse(result["needs_clarification"])
        self.assertEqual(result["table"], "customers")

    def test_product_question(self):
        result = check_clarification(
            "Show product price",
            TEST_SCHEMA
        )
        self.assertFalse(result["needs_clarification"])
        self.assertEqual(result["table"], "products")

    def test_order_question(self):
        result = check_clarification(
            "Show order quantity",
            TEST_SCHEMA
        )
        self.assertFalse(result["needs_clarification"])
        self.assertEqual(result["table"], "orders")

    def test_ambiguous_question(self):
        result = check_clarification(
            "Show them",
            TEST_SCHEMA
        )
        self.assertTrue(result["needs_clarification"])

    def test_empty_question(self):
        result = check_clarification(
            "",
            TEST_SCHEMA
        )
        self.assertTrue(result["needs_clarification"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
