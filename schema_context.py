
import psycopg2
from pathlib import Path
from dotenv import dotenv_values

env_path = Path(__file__).with_name("database_config.env")
config = dotenv_values(env_path)


def get_database_schema():

    connection = psycopg2.connect(
        host=config.get("DB_HOST"),
        database=config.get("DB_NAME"),
        user=config.get("DB_USER"),
        password=config.get("DB_PASSWORD"),
        port=config.get("DB_PORT")
    )

    cursor = connection.cursor()

    query = """
    SELECT table_name, column_name, data_type
    FROM information_schema.columns
    WHERE table_schema = 'public'
    ORDER BY table_name, ordinal_position;
    """

    cursor.execute(query)
    schema = cursor.fetchall()

    schema_text = ""
    current_table = ""

    for table, column, data_type in schema:

        if table != current_table:
            current_table = table
            schema_text += f"\nTable: {table}\n"

        schema_text += f"- {column} ({data_type})\n"

    cursor.close()
    connection.close()

    return schema_text


if __name__ == "__main__":

    schema = get_database_schema()

    print("AI DATABASE CONTEXT")
    print("-------------------")
    print(schema)
