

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

    city = input("Enter city name: ")

    query = "SELECT name, city FROM customers WHERE LOWER(city) = LOWER(%s);"

    cursor.execute(query, (city,))

    results = cursor.fetchall()

    if results:
        print("\nCustomers from", city, ":")

        for row in results:
            print(row[0], "|", row[1])
    else:
        print("No customers found in this city.")

    cursor.close()
    connection.close()

except Exception as error:
    print("Error:", error)
