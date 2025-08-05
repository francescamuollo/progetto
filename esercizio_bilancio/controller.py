from flask import Flask, request, render_template, redirect

from repository.operazione_repository import elenco_operazioni_repo, registrazione_operazione_repo, \
    eliminazione_operazione_repo, dati_operazione_repo, aggiornamento_operazione_repo, calcolo_bilancio_repo
from model.operazione import Operazione

# istanziazione applicazione web di tipo Flask
app = Flask(__name__)

# funzione per ottenere home page
@app.get("/")
def get_index():
    lista_operazioni = elenco_operazioni_repo()
    totale_bilancio = calcolo_bilancio_repo()
    return render_template("index.html", lista_operazioni=lista_operazioni, totale_bilancio=totale_bilancio)

@app.get("/form")
def get_form():
    id_operazione = request.args.get("id") # None se parametro id non presente (registrazione), oppure "n" se abbiamo il parametro (arrivo tramite link di modifica)
    if id_operazione: # predisposizione per modifica
        operazione = dati_operazione_repo(id_operazione) # recupera persona da db
        return render_template("form.html", operazione=operazione) # se la richiesta è arrivata ed è di modifica, recupero dal db la persona da modificare e la rendo accessibile nel form html
    return render_template("form.html")

@app.post("/form")
def gestione_form():
    dati_form = request.form
    print(dati_form, type(dati_form))
    if not dati_form.get("id"):  # registrazione nuova persona
        operazione = Operazione(data=dati_form.get("data"), descrizione=dati_form.get("descrizione"), importo=dati_form.get("importo"))
        registrazione_operazione_repo(operazione)
    else:  # modifica persona esistente
        operazione = Operazione(dati_form.get("id"), dati_form.get("data"), dati_form.get("descrizione"), dati_form.get("importo"))
        aggiornamento_operazione_repo(operazione)
    return redirect("/")

@app.get("/elimina")
def gestione_eliminazione():
    id_operazione = request.args.get("id")
    eliminazione_operazione_repo(id_operazione)
    return redirect("/")

# blocco condizionale di eseguibilità
if __name__ == "__main__":
    app.run(debug=True)