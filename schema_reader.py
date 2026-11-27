

import psycopg2

try:
    connection = psycopg2.connect(
        host="localhost",
        database="textsql_db",
        user="postgres",
        password="Khan786@",
        port="5432"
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

    print("DATABASE SCHEMA")
    print("----------------")

    current_table = ""

    for table, column, data_type in schema:

        if table != current_table:
            current_table = table
            print("\nTable:", table)

        print("  Column:", column, "| Type:", data_type)

    cursor.close()
    connection.close()

except Exception as error:
    print("Error:", error)
