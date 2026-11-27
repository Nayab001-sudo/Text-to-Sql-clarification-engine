
import sqlglot
from sqlglot import exp


def validate_sql(sql_query: str) -> dict:

    if not sql_query or not sql_query.strip():
        return {
            "valid": False,
            "message": "SQL query is empty."
        }

    try:
        statements = [
            statement
            for statement in sqlglot.parse(sql_query, read="postgres")
            if statement is not None
        ]

    except sqlglot.errors.ParseError:
        return {
            "valid": False,
            "message": "Invalid SQL syntax."
        }

    if len(statements) != 1:
        return {
            "valid": False,
            "message": "Only one SQL statement is allowed."
        }

    statement = statements[0]

    if not isinstance(statement, exp.Select):
        return {
            "valid": False,
            "message": "Only SELECT queries are allowed."
        }

    forbidden_types = (
        exp.Insert,
        exp.Update,
        exp.Delete,
        exp.Drop,
        exp.Alter,
        exp.Create,
        exp.Command,
        exp.Into
    )

    for sql_type in forbidden_types:
        if statement.find(sql_type):
            return {
                "valid": False,
                "message": f"Forbidden SQL operation: {sql_type.__name__}"
            }

    return {
        "valid": True,
        "message": "SQL query is valid."
    }


if __name__ == "__main__":

    test_queries = [
        "SELECT * FROM customers;",
        "DELETE FROM customers;",
        "SELECT * FROM customers; DROP TABLE customers;",
        "SELECT * INTO new_table FROM customers;",
        "SELECT * FROM products;"
    ]

    for query in test_queries:
        print("\nQuery:", query)
        print("Result:", validate_sql(query))
