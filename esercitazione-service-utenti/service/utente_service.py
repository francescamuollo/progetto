from model.utente import Utente
from repository.repository import Repository

class UtenteService:

    def __init__(self):
        self.repository = Repository()

    def registrazione_utente(self, corpo_richiesta):
        esito_validazione = Utente.validazione_registrazione(corpo_richiesta)
        if not esito_validazione[0]:
            return {"codice": 400, "messaggio": esito_validazione[1]}, 400
        utente = Utente.deserializzazione(corpo_richiesta)
        if self.utenti_per_codice_fiscale(utente.codice_fiscale)[1] != 404:
            return {"codice": 409, "messaggio": "Utente già registrato"}, 409
        print(utente)
        # inviamo l'oggetto Cliente al database
        sql = "INSERT INTO utenti (nome, cognome, codice_fiscale, mail) VALUES (%s,%s,%s,%s)"
        valori = (utente.nome, utente.cognome, utente.codice_fiscale, utente.mail)
        ottenuto_db = self.repository.manipolazione(sql, valori)
        if isinstance(ottenuto_db, str):
            return {"codice": 500, "messaggio": ottenuto_db}, 500
        return {"codice": 201, "messaggio": "Utente Registrato"}, 201

    def disiscrizione_utente(self, codice_fiscale):
        ottenuto_db = self.repository.manipolazione("DELETE FROM utenti WHERE codice_fiscale=%s", (codice_fiscale,))
        if isinstance(ottenuto_db, str):
            return {"codice": 500, "messaggio":ottenuto_db}, 500
        elif ottenuto_db == 0:
            return {"codice": 404, "messaggio": "Utente non trovato"}, 404
        return {"codice": 202, "messaggio": "Utente Eliminato"},

# metodo di servizio per endpoint elenco utenti
    def elenco_utenti(self):
        ottenuto_db = self.repository.recupero_multiplo("SELECT * FROM utenti")
        if isinstance(ottenuto_db, str):
            return {"codice": 500, "messaggio":ottenuto_db}, 500
        elif ottenuto_db == ():
            return {"codice": 204, "messaggio": "Nessun Utente Registrato"}, 204
        return [Utente(*record).serializzazione() for record in ottenuto_db], 200 # da db su xampp mi arriva una tupla, che recupero come lista e poi trasformo l'oggetto utente in json tramite serializzazione

    def utenti_per_catasto(self, codice_catasto):
        sql = "SELECT * FROM utenti WHERE SUBSTR(codice_fiscale, 12, 4) = %s"
        valori = (codice_catasto,)
        ottenuto_db = self.repository.recupero_multiplo(sql, valori)
        if isinstance(ottenuto_db, str):
            return {"codice": 500, "messaggio":ottenuto_db}, 500
        elif ottenuto_db == ():
            return {"codice": 204, "messaggio": "Utente non trovato con il codice inserito"}, 204
        return [Utente(*record).serializzazione() for record in ottenuto_db], 200

    def utenti_per_codice_fiscale(self, codice_fiscale):
        sql = "SELECT * FROM utenti WHERE codice_fiscale = %s"
        valori = (codice_fiscale,)
        ottenuto_db = self.repository.recupero_singolo(sql, valori)
        if isinstance(ottenuto_db, str):
            return {"codice": 500, "messaggio":ottenuto_db}, 500
        elif not ottenuto_db:
            return {"codice": 404, "messaggio": "Utente non trovato con il codice inserito"}, 404
        return Utente(*ottenuto_db).serializzazione(), 200