
import unittest

from sql_validator import validate_sql


class TestSQLValidator(unittest.TestCase):

    def test_valid_select(self):
        result = validate_sql("SELECT * FROM customers;")
        self.assertTrue(result["valid"])

    def test_delete_rejected(self):
        result = validate_sql("DELETE FROM customers;")
        self.assertFalse(result["valid"])

    def test_update_rejected(self):
        result = validate_sql(
            "UPDATE customers SET name = 'Ali';"
        )
        self.assertFalse(result["valid"])

    def test_drop_rejected(self):
        result = validate_sql("DROP TABLE customers;")
        self.assertFalse(result["valid"])

    def test_multiple_queries_rejected(self):
        result = validate_sql(
            "SELECT * FROM customers; DROP TABLE customers;"
        )
        self.assertFalse(result["valid"])

    def test_empty_query_rejected(self):
        result = validate_sql("")
        self.assertFalse(result["valid"])

    def test_select_into_rejected(self):
        result = validate_sql(
            "SELECT * INTO new_table FROM customers;"
        )
        self.assertFalse(result["valid"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
