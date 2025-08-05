import pymysql

from persona import Persona


# ogni volta che l'app deve interagire col db deve essere aperta una connessione
# aprire una connessione richiede:
# localizzazione del server MySQL (quando il db è in remoto bisogna specificare ip del pc in cui si trova e porta a cui corrisponde il servizio - es 3306) + Credenziali + Database di riferimento
# Al termine della singola operazione la connessione deve essere chiusa

# funzione ausiliaria per ottenere la connessione al db ogni volta che serve
def _get_connection(): # # Mettere un _ all'inizio del nome di una funzione o variabile suggerisce che quella funzione o variabile è convenzionale e indica che è pensata per essere usata solo all'interno della classe o del modulo, e non da codice esterno
    return pymysql.connect(
        host="localhost", # "127.0.0.1" in alternativa a local host
        port=3306,
        user="root",
        password="", # stringa vuota perchè con None da sottolineatura
        database="sql_01"
    )

# funzione per registrazione di un nuovo oggetto Persona nel database
def registrazione_persona_repo(persona): # stiamo interagendo con una risorsa esterna quindi dobbiamo gestire con un try except: Il blocco try-except permette di gestire questi errori senza interrompere il flusso del programma in modo non previsto. Se qualcosa va storto durante l'interazione con una risorsa esterna, il programma può reagire in modo appropriato, come loggare l'errore, riprovare l'operazione, o fornire un messaggio utente più chiaro senza causare il crash dell'intero programma
    try:
        with _get_connection() as connection: # chiusura connessione tramite costrutto with
            with connection.cursor() as cursor: # viene chiuso cursor
                sql = "INSERT INTO persone (nome, cognome, eta) VALUES (%s, %s, %s)" # %s sono dei segnaposto che indicano che devono essere sostituiti da un valore che corrisponde a quelli nella prima parentesi
                valori = persona.nome, persona.cognome, persona.eta # valori che vanno nei segnaposto in ordine specificato dalla posizione
                cursor.execute(sql, valori) # prepariamo istruzioni e tupla; cursor non è in modalità autocommit, quindi non fa si che i dati arrivino direttamente al database - per rendere effettiva questa cosa:
                connection.commit() # questo porta la registrazione effettiva del record sul database
                return cursor.rowcount # conteggio righe interessate dalle operazioni di insert
    except Exception as e:
        print(e) # print eccezione
        return None

# funzione per ottenere un oggetto Persona dal database (ricerca per id)
def dati_persona_repo(id): # passiamo id così viene effettuata la ricerca
    try:
        with _get_connection() as connection:
            with connection.cursor() as cursor:
                sql= "SELECT * FROM persone WHERE id=%s"
                valori = id, # virgola perchè deve essere una tupla anche se è solo un elemento
                cursor.execute(sql, valori) # valori: tupla da cui estrarre info per sostituire marker (segnaposto)
                # no commit perchè non stiamo inviando un'istruzione di manipolazione dati, ma solo di lettura
                risultato = cursor.fetchone() # tupla con dati record in ordine colonne oppure None se non trova niente; fetchone serve a recuperare una singola riga di risultati da una query SQL
                if risultato:
                    return Persona(risultato[0], risultato[1], risultato[2], risultato[3])
                else:
                    return "Persona Non Trovata" # ci è stato fornito un identificativo che non trova riscontro nel db
    except Exception as e:
        print(e)
        return None # persona repo può ritornare 3 valori: oggetto persona se tutto va bene; stringa se è andato bene ma non abbiamo trovato nulla; None se è andato male qualcosa con l'interazione col db

# funzione per ottenere una lista di oggetti Persona dal database (lettura generale)
def elenco_persone_repo():
    try:
        with _get_connection() as connection:
            with connection.cursor() as cursor:
                sql = "SELECT * FROM persone"
                # no tupla valori perchè non abbiamo niente da andare a sostituire
                cursor.execute(sql)
                risultato = cursor.fetchall() # perchè non restituisce una riga ma quelle che ci sono
                return [Persona(id, nome, cognome, eta) for id, nome, cognome, eta in risultato] # così restituisce una lista di oggetti persona; con print(risultato) una tupla di tuple
    except Exception as e:
        print(e)
        return None

# funzione per aggiornamento dati di un oggetto Persona nel database
def aggiornamento_persona_repo(persona):
    try:
        with _get_connection() as connection:
            with connection.cursor() as cursor:
                sql = "UPDATE persone SET nome=%s, cognome=%s, eta=%s WHERE id=%s" # va la clausola di where altrimenti sovrascrive tutto
                valori = persona.nome, persona.cognome, persona.eta, persona.id # nuovo nome, cognome ed età
                cursor.execute(sql, valori)
                connection.commit() # commit perchè è sempre un'operazione di manipolazione
                return cursor.rowcount
    except Exception as e:
        print(e)
        return None

# funzione per eliminazione di un oggetto Persona dal database (identificata mediante id)
def eliminazione_persona_repo(id):
    try:
        with _get_connection() as connection:
            with connection.cursor() as cursor:
                sql = "DELETE FROM persone WHERE id=%s"
                valori = id,
                cursor.execute(sql, valori)
                connection.commit() # commit perchè è sempre un'operazione di manipolazione
                return cursor.rowcount
    except Exception as e:
        print(e)
        return None

# funzione per ottenere una lista di oggetti Persona dal database con ricerca su caratteri cognome
def elenco_persone_like_cognome_repo(sequenza_cercata):
    try:
        with _get_connection() as connection:
            with connection.cursor() as cursor:
                # il like si usa con % che però va in conflitto con il % del segnaposto, quindi si fa così:
                sql = "SELECT * FROM persone WHERE cognome LIKE %s"
                valori = f"%{sequenza_cercata}%", # virgola perchè deve essere una tupla
                cursor.execute(sql, valori)
                risultato = cursor.fetchall()
                return [Persona(id, nome, cognome, eta) for id, nome, cognome, eta in risultato]
    except Exception as e:
        print(e)
        return None