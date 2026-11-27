
def create_sql_prompt(user_question, database_schema):

    prompt = f"""
You are an expert PostgreSQL SQL assistant.

Your task is to convert the user's question into a valid PostgreSQL SQL query.

DATABASE SCHEMA:
{database_schema}

USER QUESTION:
{user_question}

RULES:
1. Generate only SELECT queries.
2. Use only tables and columns from the database schema.
3. Do not invent table names or column names.
4. Use correct PostgreSQL syntax.
5. Do not execute the query.
6. Return only the SQL query.
7. Never generate DELETE, UPDATE, DROP or INSERT queries.

SQL QUERY:
"""

    return prompt


if __name__ == "__main__":

    schema = """
    Table: customers
    - customer_id (integer)
    - name (character varying)
    - email (character varying)
    - city (character varying)
    """

    question = "Show all customers from Mumbai"

    prompt = create_sql_prompt(question, schema)

    print(prompt)
