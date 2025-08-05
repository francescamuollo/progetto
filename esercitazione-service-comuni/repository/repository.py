import pymysql
from model.comune import Comune

class Repository:

    # metodo generico per recupero set di dati multiplo
    def recupero_multiplo(self, sql, valori=None):
        try:
            with self._get_connection() as connection:
                with connection.cursor() as cursor:
                    if valori:
                        cursor.execute(sql, valori)
                    else:
                        cursor.execute(sql)
                    return cursor.fetchall()
        except Exception as e:
            print(e)
            return "Errore Database"

    # metodo generico per recupero set di dati multiplo
    def recupero_singolo(self, sql, valori):
        try:
            with self._get_connection() as connection:
                with connection.cursor() as cursor:
                    if valori:
                        cursor.execute(sql, valori)
                    else:
                        cursor.execute(sql)
                    return cursor.fetchone()
        except Exception as e:
            print(e)
            return "Errore Database"

    # metodo per ottenere la connessione al database
    @staticmethod
    def _get_connection():
        return pymysql.connect(
        host = 'localhost',
        port = 3306,
        user = 'root',
        password = '',
        database = 'esercizio_service_comuni'
        )

    # metodo generico per operazioni di manipolazione dati
    def manipolazione(self, sql, valori):
        try:
            with self._get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(sql, valori)
                    connection.commit()
                    return cursor.rowcount
        except Exception as e:
            print(e)
            return None

    def manipolazione_doppia_registrazione(self, sql_1, valori_1, sql_2, valori_2):
        connection = None
        try:
            connection = self._get_connection()
            with connection.cursor() as cursor:
                cursor.execute(sql_1, valori_1)
                valori_2.append(cursor.lastrowid)
                valori_tupla_2 = tuple(valori_2)
                cursor.execute(sql_2, valori_tupla_2)
                connection.commit()
                return cursor.rowcount
        except Exception as e:
            print(e)
            if connection and connection.open:
                connection.rollback()
            return "Errore Registrazione"
        finally:
            if connection and connection.open:
                connection.close()

    def manipolazione_doppia_generica(self, sql_1, valori_1, sql_2, valori_2):
        connection = None
        try:
            connection = self._get_connection()
            with connection.cursor() as cursor:
                cursor.execute(sql_1, valori_1)
                cursor.execute(sql_2, valori_2)
                connection.commit()
                return cursor.rowcount
        except Exception as e:
            print(e)
            if connection and connection.open:
                connection.rollback()
            return "Errore Registrazione"
        finally:
            if connection and connection.open:
                connection.close()