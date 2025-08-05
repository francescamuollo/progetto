from flask import Flask, request
from service.utente_service import UtenteService
from service.post_service import PostService

app = Flask(__name__)

utente_service = UtenteService()
post_service = PostService()


# ********************* ENDPOINT UTENTE *********************** #
# endpoint #1 elenco utente
# localhost:5000/social/utenti/get
@app.get("/social/utenti/get")
def endpoint_elenco_utenti():
    return utente_service.elenco_utenti()

# localhost:5000/social/post/get
@app.get("/social/post/get")
def endpoint_elenco_post():
    return post_service.elenco_post()


if __name__ == "__main__":
    app.run(debug=True)