from flask import Flask, request
from service.utente_service import UtenteService

# istanziazione applicazione web di tipo Flask
app = Flask(__name__)

# istanziazione componenti service (creo oggetto per chiamare funzioni)
utente_service = UtenteService()

# localhost:5000/utenti/create
@app.post("/utenti/create")
def endpoint_registrazione_utente():
    corpo_richiesta = request.json # intercetta i dati registrati
    print(corpo_richiesta)
    return utente_service.registrazione_utente(corpo_richiesta)

# localhost:5000/utenti/delete/<codice fiscale>
@app.delete("/utenti/delete/<codice_fiscale>")
def endpoint_disiscrizione_utente(codice_fiscale):
    return utente_service.disiscrizione_utente(codice_fiscale)

# localhost:5000/utenti/get
@app.get("/utenti/get")
def endpoint_elenco_utenti():
    return utente_service.elenco_utenti()

# localhost:5000/utenti/get/<codice catastale>
@app.get("/utenti/get/<codice_catastale>")
def endpoint_utenti_per_catasto(codice_catastale):
    return utente_service.utenti_per_catasto(codice_catastale)

# localhost:5000/utenti/get/data/<codice fiscale>
@app.get("/utenti/get/data/<codice_fiscale>")
def endpoint_utenti_per_codice_fiscale(codice_fiscale):
    return utente_service.utenti_per_codice_fiscale(codice_fiscale)






# blocco condizionale di eseguibilità
if __name__ == "__main__":
    app.run()