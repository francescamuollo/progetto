from repository import get_connection
from articolo import Articolo
from categoria import Categoria

# funzione per ottenere una lista di oggetti Articolo con info complete
def elenco_articoli_repo():
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                sql = "SELECT * FROM articoli JOIN categorie ON articoli.id_categoria=categorie.id" # questo permette di recuperare le info da tutte le tabelle - è un inner join (di default)
                cursor.execute(sql)
                risultato = cursor.fetchall()
                # print(risultato) ci restituisce una tupla di tuple con elementi articoli e elementi categoria (l'id categoria si ripete quindi dobbiamo levarlo; quindi possiamo strutturare prima una lista vuota articoli e poi categoria, come segue):
                articoli = []
                for record in risultato:
                    categoria = Categoria(id=record[4], descrizione=record[5])
                    articolo = Articolo(id=record[0], nome=record[1], prezzo=record[2], categoria=categoria) # in questo modo ogni articolo ha la sua categoria con info complete e senza ripetizioni
                    articoli.append(articolo) # così ottengo una lista di articoli
                return articoli
    except Exception as e:
        print(e)
        return None

# funzione per ottenere elenco Articoli di una determinata categoria
def articoli_categoria_repo(cursor, categoria):
    sql = "SELECT * FROM articoli WHERE id_categoria=%s"
    valori = categoria.id,
    cursor.execute(sql, valori)
    risultato = cursor.fetchall()
    categoria.articoli = [Articolo(id, nome, prezzo) for id, nome, prezzo, id_cat in risultato]