import pymysql
from model.persona import Persona

# funzione ausiliaria per ottenere la connessione al db ogni volta che serve
def _get_connection():
    return pymysql.connect(
        host="localhost",
        port=3306,
        user="root",
        password="",
        database="sql_01"
    )

# funzione per ottenere elenco di Persone dal db
def elenco_persone_repo():
    # try except perchè interagiamo con una risorsa esterna e quindi potrebbero esserci errori di qualsiasi genere
    try:
        with _get_connection() as connection: #Assicura che la connessione al database venga correttamente chiusa (rilasciando le risorse) anche se si verificano errori all'interno del blocco with. L'oggetto connessione restituito da _get_connection() viene assegnato alla variabile connection. È attraverso questo oggetto connection che potrai interagire con il database.
            with connection.cursor() as cursor: #Il metodo cursor() dell'oggetto connection crea un oggetto cursore. Un cursore ti permette di eseguire comandi SQL sul database e di recuperare i risultati delle query.
                sql = "SELECT * FROM persone"
                cursor.execute(sql) # Questo metodo del cursore esegue la query SQL che è stata precedentemente definita nella variabile sql
                risultato = cursor.fetchall() #Questo metodo del cursore recupera tutti i risultati (tutte le righe) della query SQL appena eseguita. Ogni riga del risultato è tipicamente restituita come una tupla
                return [Persona(id, nome, cognome, eta) for id, nome, cognome, eta in risultato] #Questo itera attraverso ogni elemento (ogni riga) nella lista risultato. Si assume che ogni riga restituita dalla query SELECT * FROM persone contenga quattro colonne nell'ordine: id, nome, cognome, e eta. Python tenta di "spacchettare" ogni tupla o oggetto simile a tupla in queste quattro variabili. Per ogni riga spacchettata, viene creata una nuova istanza di una classe chiamata Persona
    except Exception as e:
        print(e)
        return []

# funzione per registrare un oggetto Persona nel db
def registrazione_persona_repo(persona):
    try:
        with _get_connection() as connection:
            with connection.cursor() as cursor:
                sql = "INSERT INTO persone (nome,cognome,eta) VALUES(%s,%s,%s)" #%s: marker che poi si andranno a sostituire con valori dinamici
                valori = persona.nome, persona.cognome, persona.eta # tupla valori con ordine corrispondente con cui i valori sostituiscono i marker
                cursor.execute(sql, valori)
                connection.commit()
    except Exception as e:
        print(e)

# funzione per eliminare una Persona dal db (identificata mediante id)
def eliminazione_persona_repo(id):
    try:
        with _get_connection() as connection:
            with connection.cursor() as cursor:
                sql = "DELETE FROM persone WHERE id=%s"  # %s: marker che poi si andranno a sostituire con valori dinamici
                valori = id,  # tupla valori con ordine corrispondente con cui i valori sostituiscono i marker
                cursor.execute(sql, valori)
                connection.commit()
    except Exception as e:
        print(e)

# funzione per ottenere una Persona dal db (identificata mediante id)
def dati_persona_repo(id):
    try:
        with _get_connection() as connection:
            with connection.cursor() as cursor:
                sql = "SELECT * FROM persone WHERE id=%s"  # %s: marker che poi si andranno a sostituire con valori dinamici
                valori = id,  # tupla valori con ordine corrispondente con cui i valori sostituiscono i marker
                cursor.execute(sql, valori)
                risultato = cursor.fetchone()
                return Persona(risultato[0], risultato[1], risultato[2], risultato[3])
    except Exception as e:
        print(e)
        return None

# funzione per aggiornare un oggetto Persona nel db (tutto tranne id)
def aggiornamento_persona_repo(persona):
    try:
        with _get_connection() as connection:
            with connection.cursor() as cursor:
                sql = "UPDATE persone SET nome=%s, cognome=%s, eta=%s WHERE id=%s" #%s: marker che poi si andranno a sostituire con valori dinamici
                valori = persona.nome, persona.cognome, persona.eta, persona.id # tupla valori con ordine corrispondente con cui i valori sostituiscono i marker
                cursor.execute(sql, valori)
                connection.commit()
    except Exception as e:
        print(e)


