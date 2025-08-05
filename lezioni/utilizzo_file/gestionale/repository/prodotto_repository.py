import csv

from utilizzo_file.gestionale.model.prodotto import Prodotto

# costante per riferimento al file di archiviazione
_FILE_PATH = "magazzino.csv"

# funzione per leggere il contenuto del file ottenendo una lista di oggetti Prodotto
def elenco_prodotti():
    try:
        with open(_FILE_PATH) as file: # L'utilizzo di with garantisce che il file venga chiuso correttamente, anche in caso di errori
            contenuto = csv.reader(file) # ritorna una struttura iterabile; crea un oggetto lettore CSV, che permette di leggere le righe del file come liste di stringhe
            next(contenuto) # spostiamo il cursore a partire dalla seconda riga (ovvero le intestazioni)
            prodotti = []
            for riga in contenuto:
                # print(riga, type(riga))
                prodotto = Prodotto()
                prodotto.id = int(riga[0])
                prodotto.tipologia = riga[1]
                prodotto.marca = riga[2]
                prodotto.modello = riga[3]
                prodotto.prezzo = float(riga[4])
                prodotti.append(prodotto)
            return prodotti
    except Exception as e:
        print(e)
        return None # viene ritornato un valore nullo a causa di un problema

# funzione ausiliaria per generare id progressivo in fase di registrazione prodotto
def _generatore_id():
    prodotti = elenco_prodotti()
    if prodotti is None:
        return None
    if len(prodotti) == 0:
        return 1
    return max(list(map(lambda prodotto: prodotto.id, prodotti))) + 1 # trasformiamo una lista con oggetti prodotto in una lista di ID dei prodotti; max = restituisce il massimo +1

# funzione per registrare un nuovo prodotto nel file
def registrazione_prodotto(prodotto): # prodotto contiene le info in input
    id_nuovo_prodotto = _generatore_id()
    if id_nuovo_prodotto is None:
        return "Problemi con il file di archiviazione"
    try:
        with open(_FILE_PATH, "a", newline="") as file: #append perchè non vogliamo sovrascrivere vogliamo solo aggiungere un prodotto
            writer = csv.writer(file)
            writer.writerow([id_nuovo_prodotto, prodotto.tipologia, prodotto.marca, prodotto.modello, prodotto.prezzo]) #writerow scrive una singola riga e vuole che venga passato un iterabile che contiene i vari dati
            return "Prodotto registrato correttamente"
    except Exception as e:
        print(e)
        return "Registrazione impossibile"

# funzione per eliminare un prodotto dal fine
def eliminazione_prodotto(magazzino): # la lista magazzino è già senza prodotto eliminato
    try:
        with open(_FILE_PATH, "w", newline="") as file: #newline elimina riga in piu che da problemi
            writer = csv.writer(file) # ci permette di fare le operazioni di scrittura
            writer.writerow(["Id", "Tipologia", "Marca", "Prezzo"])
            writer.writerows([prodotto.to_list() for prodotto in magazzino]) # riceviamo la lista e per ogni prodotto creiamo una lista con dentro gli attributi sfruttando il metodo to list
            return "Prodotto Eliminato"
    except Exception as e:
        print(e)
        return "Eliminazione impossibile"
