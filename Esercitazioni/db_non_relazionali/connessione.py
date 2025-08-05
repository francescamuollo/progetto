import mysql.connector
config = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "residenti"
}

try:
    conn = mysql.connector.connect(**config)

    if conn.is_connected():
        print("Connessione al database riuscita!")

        cursor = conn.cursor()

        query = "SELECT * FROM cosenza"
        cursor.execute(query)

        records = cursor.fetchall()

        for record in records:
            print(record)

        cursor.close()
        conn.close()
        print("Connessione chiusa.")

except mysql.connector.Error as err:
    print(f"Errore di connessione: {err}")
