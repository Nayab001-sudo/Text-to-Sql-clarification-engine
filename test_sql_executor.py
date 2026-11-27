
import unittest
from unittest.mock import patch, MagicMock

from sql_executor import execute_sql


class TestSQLExecutor(unittest.TestCase):

    def test_invalid_delete_query(self):
        result = execute_sql("DELETE FROM customers;")

        self.assertFalse(result["success"])

    def test_empty_query(self):
        result = execute_sql("")

        self.assertFalse(result["success"])

    @patch("sql_executor.psycopg2.connect")
    def test_valid_select_query(self, mock_connect):

        mock_connection = MagicMock()
        mock_cursor = MagicMock()

        mock_connect.return_value = mock_connection
        mock_connection.cursor.return_value = mock_cursor

        mock_cursor.description = [
            ("customer_id",),
            ("name",)
        ]

        mock_cursor.fetchall.return_value = [
            (1, "Ali"),
            (2, "Ahmed")
        ]

        result = execute_sql(
            "SELECT * FROM customers;"
        )

        self.assertTrue(result["success"])
        self.assertEqual(len(result["results"]), 2)

        mock_connection.set_session.assert_called_once_with(
            readonly=True
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
