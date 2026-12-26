from database import get_connection

try:
    connection = get_connection()

    print("Oracle Database Connected Successfully!")

    cursor = connection.cursor()

    cursor.execute("SELECT USER FROM DUAL")

    result = cursor.fetchone()

    print("Connected User:", result[0])

    cursor.close()
    connection.close()

except Exception as e:
    print("Connection Error:", e)