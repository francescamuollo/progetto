import pymysql

# funzione invocabile al bisogno per ottenere la connessione
def get_connection(): #senza _ davanti perchè non è utilizzabile solo nel modulo in cui è definito; in questo caso non è privata, possiamo usarla anche fuori dal modulo
    return pymysql.connect(
        host="localhost",
        port=3306,
        user="root",
        password="",
        database="db_magazzino"
    )