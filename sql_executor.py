
import psycopg2
from pathlib import Path
from dotenv import dotenv_values

from sql_validator import validate_sql


# Load database configuration
env_path = Path(__file__).with_name("database_config.env")
config = dotenv_values(env_path)


def execute_sql(sql_query):

    # Step 1: Validate SQL
    validation = validate_sql(sql_query)

    if not validation["valid"]:
        return {
            "success": False,
            "message": validation["message"],
            "results": []
        }

    connection = None
    cursor = None

    try:
        # Step 2: Connect to PostgreSQL
        connection = psycopg2.connect(
            host=config.get("DB_HOST"),
            database=config.get("DB_NAME"),
            user=config.get("DB_USER"),
            password=config.get("DB_PASSWORD"),
            port=config.get("DB_PORT")
        )

        # Step 3: Enable read-only transaction
        connection.set_session(readonly=True)

        cursor = connection.cursor()

        # Step 4: Execute SQL
        cursor.execute(sql_query)

        results = cursor.fetchall()

        # Step 5: Get column names
        columns = [
            description[0]
            for description in cursor.description
        ]

        return {
            "success": True,
            "message": "Query executed successfully.",
            "columns": columns,
            "results": results
        }

    except Exception as error:

        return {
            "success": False,
            "message": str(error),
            "results": []
        }

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()


if __name__ == "__main__":

    query = "SELECT * FROM customers LIMIT 5;"

    result = execute_sql(query)

    print("\nExecution Result:")
    print(result)
