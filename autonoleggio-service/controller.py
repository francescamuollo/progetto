from flask import Flask, request # interagire con richiesta per estrarre informazioni (request)
from service.cliente_service import ClienteService # aggancio tra controller e cliente service
from service.autovettura_service import AutovetturaService
from service.marca_service import MarcaService

# istanziazione applicazione web di tipo Flask -> colleghiamo lo script controller alla web application
app = Flask(__name__)

# il controller deve essere e può essere uno solo su python

# istanziazione componenti service -> per poter invocare i metodi service dobbiamo avere in controller un oggetto di tipo cliente service e automaticamente i suoi metodi di istanza
cliente_service = ClienteService() # costruisco l'oggetto
autovettura_service = AutovetturaService()
marca_service = MarcaService()

# gli endpoint sono funzioni che gestiscono delle richieste, che universalmente assumono il nome di endpoint (punti terminali usati dalle app consumer per usufruire dei servizi)
# ******************************** ENDPOINT CLIENTI ********************************* #

# endpoint #1: registrazione cliente
# localhost:5000/noleggio/clienti/create
@app.post("/noleggio/clienti/create")
def endpoint_registrazione_cliente():
    corpo_richiesta = request.json # la richiesta quando arriva ha un corpo e usiamo request per accedere alla proprietà json
    print(corpo_richiesta)
    return cliente_service.registrazione_cliente(corpo_richiesta)

#endopoint #2: aggiornamento dati cliente
# localhost:5000/noleggio/clienti/update/<id cliente> # id cliente è la parte variabile per questo la mettiamo tra <> ma è sempre parte dell'indirizzo
@app.put("/noleggio/clienti/update/<int:id>") #<tipo dato: chiave identificativa>
def endpoint_aggiornamento_cliente(id):
    corpo_richiesta = request.json # per recuperare oggetto su postman
    print(corpo_richiesta, id)
    return cliente_service.aggiornamento_cliente(corpo_richiesta, id)

# endopoint #3: eliminazione cliente
# localhost:5000/noleggio/clienti/delete/<id cliente>
@app.delete("/noleggio/clienti/delete/<int:id>")
def endpoint_eliminazione_cliente(id):
# non c'è corpo richiesta
    return cliente_service.eliminazione_cliente(id) # al posto di return "" metto return direttamente eliminazione dal momento che ho deciso di gestire l'errore (cerca approfondimenti)

# endpoint #4: dati cliente
# localhost:5000/noleggio/clienti/get/<id cliente>
@app.get("/noleggio/clienti/get/<int:id>")
def endpoint_dati_cliente(id):
    return cliente_service.dati_cliente(id)

# endpoint #5: elenco clienti
# localhost:5000/noleggio/clienti/get
@app.get("/noleggio/clienti/get")
def endpoint_elenco_clienti():
    return cliente_service.elenco_clienti()

# endpoint #6: login cliente
#localhost:5000/noleggio/clienti/login
@app.put("/noleggio/clienti/login")
def endpoint_login_cliente():
    return cliente_service.login_cliente(request.json)

# endpoint #7: logout cliente
# localhost:5000/noleggio/clienti/logout
@app.delete("/noleggio/clienti/logout")
def endpoint_logout_cliente():
    auth_header = request.headers.get("Authorization")
    print(auth_header) # riceviamo Bearer token (quindi splittiamo la prima parte per ricevere solo auth token)
    return cliente_service.logout_cliente(auth_header.split(" ")[1])

# ************************* ENDPOINT AUTOVETTURE **************************** #
# endpoint #1: elenco autovetture
# localhost:5000/noleggio/autovetture/get
@app.get("/noleggio/autovetture/get")
def endpoint_elenco_autovetture():
    return autovettura_service.elenco_autovetture()

# endpoint #2: registrazione autovettura
# localhost:5000/noleggio/autovetture/create
@app.post("/noleggio/autovetture/create")
def endpoint_registrazione_autovettura():
    corpo_richiesta = request.json
    return autovettura_service.registrazione_autovettura(corpo_richiesta)

# ***************** ENDPOINT MARCHE ************************#
# localhost:5000/noleggio/marche/get
@app.get("/noleggio/marche/get")
def endpoint_elenco_marche():
    return marca_service.elenco_marche()

# blocco condizionale di eseguibilità per individuare tra i vari file quello eseguibile
if __name__ == "__main__":
    app.run()