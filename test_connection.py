
import psycopg2

try:
    connection = psycopg2.connect(
        host="localhost",
        database="textsql_db",
        user="postgres",
        password="Khan786@",
        port="5432"
    )

    print("PostgreSQL connected successfully!")

    connection.close()

except Exception as error:
    print("Connection failed:", error)
