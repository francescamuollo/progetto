from model.cliente import Cliente
from repository.repository import Repository
import base64
import time

class ClienteService:

    # metodo di inizializzazione ( serve per creare l'oggetto di Repository necessario)
    def __init__(self):
        self.repository = Repository()

    # metodo di servizio per endpoint registrazione cliente # il controller interagisce con questo metodo di servizio
    def registrazione_cliente(self, corpo_richiesta): # passiamo il corpo richiesta perchè qui dovrà essere lavorato
        # validazione dati in entrata
        esito_validazione = Cliente.validazione_registrazione(corpo_richiesta)
        if not esito_validazione[0]:
            return {"codice": 400, "messaggio": esito_validazione[1]}, 400
        # convertiamo il json ricevuto in oggetto Cliente
        cliente = Cliente.deserializzazione(corpo_richiesta)
        print(cliente)
        # controllo univocità indirizzo mail
        if self.repository.recupero_singolo("SELECT id FROM clienti WHERE mail=%s", (cliente.mail,)): # valori sarebbe il valore da sostituire con la query; tupla: ha già quell'email
            return {"codice": 409, "messaggio": "Mail già presente"}, 409

        # inviamo l'oggetto Cliente al database
        sql = "INSERT INTO clienti (nome, cognome, mail, password, numero_patente, immagine_patente) VALUES (%s,%s,%s,%s,%s,%s)" #5 marker per 5 colonne da valorizzare
        valori = (cliente.nome, cliente.cognome, cliente.mail, cliente.password, cliente.numero_patente, cliente.immagine_patente)
        ottenuto_db = self.repository.manipolazione(sql, valori)
        if isinstance(ottenuto_db, str):
            return {"codice": 500, "messaggio":ottenuto_db}, 500
        return {"codice": 201, "messaggio": "Cliente Registrato"}, 201


    # metodo di servizio per endpoint aggiornamento dati cliente
    def aggiornamento_cliente(self, corpo_richiesta, id):
        # validazione dati in entrata
        esito_validazione = Cliente.validazione_aggiornamento(corpo_richiesta)
        if not esito_validazione[0]:
            return {"codice": 400, "messaggio": esito_validazione[1]}, 400
        # controllo per inesistenza id
        if self.dati_cliente(id)[1] != 200:
            return {"codice": 404, "messaggio": "Cliente non trovato"}, 404
        # convertiamo il json ricevuto in oggetto Cliente
        cliente = Cliente.deserializzazione(corpo_richiesta)
        # inviamo i nuovi dati del Cliente al database
        sql = "UPDATE clienti SET password=%s, numero_patente=%s, immagine_patente=%s WHERE id=%s"
        valori = cliente.password, cliente.numero_patente, cliente.immagine_patente, id # id separato perchè cliente.id darebbe None
        ottenuto_db = self.repository.manipolazione(sql, valori)
        if isinstance(ottenuto_db, str):
            return {"codice": 500, "messaggio":ottenuto_db}, 500
        return {"codice": 202, "messaggio": "Dati Cliente Aggiornati"}, 202

    # metodo di servizio per endpoint eliminazione cliente
    def eliminazione_cliente(self, id):
        ottenuto_db = self.repository.manipolazione("DELETE FROM clienti WHERE id=%s", (id,))
        if isinstance(ottenuto_db, str):
            return {"codice": 500, "messaggio":ottenuto_db}, 500
        elif ottenuto_db == 0:
                return {"codice": 404, "messaggio": "Cliente non trovato"}, 404
        return {"codice": 202, "messaggio": "Cliente Eliminato"}, 202

    # metodo di servizio per endpoint dati cliente
    def dati_cliente(self, id):
        ottenuto_db = self.repository.recupero_singolo("SELECT * FROM clienti WHERE id=%s", (id,))
        if isinstance(ottenuto_db, str):
            return {"codice": 500, "messaggio":ottenuto_db}, 500
        elif not ottenuto_db:
            return {"codice": 404, "messaggio": "Cliente non trovato"}, 404
        return Cliente(*ottenuto_db).serializzazione(), 200

    # metodo di servizio per endpoint elenco clienti
    def elenco_clienti(self):
        ottenuto_db = self.repository.recupero_multiplo("SELECT * FROM clienti")
        if isinstance(ottenuto_db, str):
            return {"codice": 500, "messaggio":ottenuto_db}, 500
        return [Cliente(*record).serializzazione() for record in ottenuto_db], 200

    # metodo di servizio per endpoint login cliente
    def login_cliente(self, corpo_richiesta):
        # verifica formattazione json in entrata
        if not corpo_richiesta.get("mail") or not corpo_richiesta.get("password"): # se nel json mancano mail o password
            return{"codice": 400, "messaggio": "Dati mancanti o errati"}, 400
        # conversione json in Cliente
        cliente = Cliente.deserializzazione(corpo_richiesta)
        # verifica login
        if not isinstance(self.repository.recupero_singolo("SELECT id FROM clienti WHERE mail=%s AND password=%s", (cliente.mail, cliente.password)), tuple):
            return {"codice": 401, "messaggio": "Login non autorizzato"}, 401
        # generazione token (univoco per ogni cliente e per singolo login di ogni cliente) e registrazione nel db
        auth_token = f"{base64.b64encode(cliente.mail.encode()).decode()}_{int(time.time())}" # prendo una stringa e la scompongo nei byte che la compongono e passo i byte alla funzione b64 che codifica i byte; decode crea poi una stringa b64 - ho un token univoco per ogni cliente; però deve essere univoco anche per login -> {int(time.time)} anche lo stesso cliente che fa login avrà token diversi perchè fatti in momenti diversi
        ottenuto_db = self.repository.manipolazione("UPDATE clienti SET auth_token=%s WHERE mail=%s", (auth_token, cliente.mail)) # agiamo sull'email dopo aver verificato che c'è, perchè è univoca come l'id
        if isinstance(ottenuto_db, str):
            return{"codice":500, "messaggio":ottenuto_db},500
        return{"codice":200, "token":auth_token},200

    # metodo di servizio per endpoint logout cliente
    def logout_cliente(self, auth_token):
        # verifica validità token
        if not isinstance(self.repository.recupero_singolo("SELECT id FROM clienti WHERE auth_token=%s", (auth_token,)), tuple): # auth token è univoco; se ritorna tupla il token è valido, altrimenti None o String (non è valido)
            return {"codice": 401, "messaggio": "Operazione Non Autorizzata"}, 401
        # annullamento token
        ottenuto_db = self.repository.manipolazione("UPDATE clienti SET auth_token=null WHERE auth_token=%s", (auth_token,))

        if isinstance(ottenuto_db, str):
            return{"codice":500, "messaggio":ottenuto_db},500
        return{"codice":202, "token": "Logout Avvenuto"},202