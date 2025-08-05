from flask import Flask, request
from service.comune_service import ComuneService

app = Flask(__name__)

comune_service = ComuneService()

# ********** ENDPOINT **********

@app.get('/comuni/get')
def endpoint_elenco_comuni():
    return comune_service.elenco_comuni()

@app.get('/comuni/get/<string:codice_catastale>')
def endpoint_get_comune_per_codice_catastale(codice_catastale):
    return comune_service.get_comune_per_codice_catastale(codice_catastale)

@app.post('/comuni/create')
def endpoint_registrazione_comune():
    corpo_richiesta = request.json
    return comune_service.registrazione_comune(corpo_richiesta)

@app.put('/comuni/modifica/<string:codice_catastale>')
def endpoint_modifica_comune_per_codice_catastale(codice_catastale):
    corpo_richiesta = request.json
    return comune_service.modifica_comune_per_codice_catastale(codice_catastale, corpo_richiesta)

@app.delete('/comuni/elimina/<string:codice_catastale>')
def endpoint_elimina_comune_per_codice_catastale(codice_catastale):
    return comune_service.elimina_comune_per_codice_catastale(codice_catastale)

if __name__ == '__main__':
    app.run()