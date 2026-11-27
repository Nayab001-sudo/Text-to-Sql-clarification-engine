
import re
from schema_context import get_database_schema


COLUMN_KEYWORDS = {
    "customers": {
        "customer_id": ["customer id", "customer ids"],
        "name": ["customer name", "customer names", "name", "names"],
        "email": ["customer email", "customer emails", "email", "emails"],
        "city": ["customer city", "city", "cities"]
    },

    "products": {
        "product_id": ["product id", "product ids"],
        "product_name": ["product name", "product names"],
        "price": ["product price", "price", "prices"],
        "category": ["product category", "category", "categories"]
    },

    "orders": {
        "order_id": ["order id", "order ids"],
        "customer_id": ["customer id"],
        "product_id": ["product id"],
        "quantity": ["quantity", "quantities"],
        "order_date": ["order date", "order dates"],
        "total_amount": ["total amount", "order amount"]
    }
}


TABLE_ALIASES = {
    "customers": ["customer", "customers"],
    "products": ["product", "products"],
    "orders": ["order", "orders"]
}


def check_clarification(user_question: str, schema: str) -> dict:

    question = user_question.strip().lower()

    if not question:
        return {
            "needs_clarification": True,
            "clarification_question": "Please enter your question."
        }

    words = re.findall(r"\b\w+\b", question)

    unclear_words = ["it", "them", "that", "those"]

    for word in unclear_words:
        if word in words:
            return {
                "needs_clarification": True,
                "clarification_question": "What exactly are you referring to?"
            }

    # Detect table from user question
    schema_tables = re.findall(r"Table:\s*(.+)", schema)
    available_tables = [table.strip().lower() for table in schema_tables]

    matched_table = None

    for table, aliases in TABLE_ALIASES.items():

        if table not in available_tables:
            continue

        if any(alias in words for alias in aliases):
            matched_table = table
            break

    if not matched_table:
        return {
            "needs_clarification": True,
            "clarification_question": "Which database table do you want to query?"
        }

    # Detect requested column
    matched_column = None

    column_mapping = COLUMN_KEYWORDS[matched_table]

    for column, keywords in column_mapping.items():

        sorted_keywords = sorted(
            keywords,
            key=len,
            reverse=True
        )

        for keyword in sorted_keywords:

            pattern = rf"\b{re.escape(keyword)}\b"

            if re.search(pattern, question):
                matched_column = column
                break

        if matched_column:
            break

    return {
        "needs_clarification": False,
        "clarification_question": None,
        "table": matched_table,
        "column": matched_column
    }


# Testing
if __name__ == "__main__":

    schema = get_database_schema()

    test_questions = [
        "Show customer name",
        "Show customer email",
        "Show product price",
        "Show order quantity",
        "Show all customers",
        "Show them",
        "Show all records"
    ]

    for question in test_questions:

        result = check_clarification(question, schema)

        print("\nQuestion:", question)
        print("Result:", result)
