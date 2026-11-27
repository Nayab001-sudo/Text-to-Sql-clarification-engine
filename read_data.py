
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

    cursor.execute("SELECT * FROM customers;")

    rows = cursor.fetchall()

    print("Customer Data:")

    for row in rows:
        print(row)

    cursor.close()
    connection.close()

except Exception as error:
    print("Error:", error)
