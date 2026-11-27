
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

    # SQL query
    query = "SELECT name, city FROM customers WHERE city = %s;"

    cursor.execute(query, ("Mumbai",))

    results = cursor.fetchall()

    print("Customers from Mumbai:")

    for row in results:
        print("Name:", row[0], "| City:", row[1])

    cursor.close()
    connection.close()

except Exception as error:
    print("Error:", error)
