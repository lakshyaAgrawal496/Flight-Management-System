import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="J@rvis",
        database="flight_management"
    )

    cursor = conn.cursor()
except mysql.connector.Error as e:
    print(f"Failed to connect{e}")

